import json
import queue
import socket
import sys
import threading
import time
from pathlib import Path
from types import SimpleNamespace

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "streamdeck-plugin"
                       / "com.felipedrummond.tuacasa.sdPlugin" / "worker"))

import pytest
import tuacasa
from tuya_sharing import CustomerDevice, Manager
from tuya_sharing import manager as sharing_manager
from tuya_sharing.customerapi import CustomerApi, CustomerTokenInfo

SECONDS_PER_REQUEST = 0.02
DEVICE_IDS = [f"device{number:02d}" for number in range(16)]


class FakeTuya:
    def __init__(self) -> None:
        self.paths = []
        self.orders = []
        self.refusal = None
        self.lock = threading.Lock()

    def post(self, path, params=None, body=None):
        if self.refusal:
            raise self.refusal
        self.orders.append(body["commands"])

    def get(self, path, params=None):
        time.sleep(SECONDS_PER_REQUEST)
        with self.lock:
            self.paths.append(path)
        if path == "/v1.0/m/life/users/homes":
            return {"success": True, "result": [{"ownerId": 7, "name": "Home"}]}
        if path == "/v1.0/m/life/ha/home/devices":
            return {"success": True, "result": [
                {"id": identifier, "name": identifier, "online": True,
                 "status": [{"code": "switch_1", "value": True}]}
                for identifier in DEVICE_IDS]}
        if path.endswith("/specifications"):
            return {"success": True, "result": {
                "functions": [{"code": "switch_1", "type": "Boolean", "values": "{}"}],
                "status": [{"code": "switch_1", "type": "Boolean", "values": "{}"}]}}
        if path.endswith("/status"):
            return {"success": True, "result": {"productKey": "p", "dpStatusRelationDTOS": [{
                "supportLocal": True, "dpId": 1, "valueConvert": "default",
                "statusCode": "switch_1", "statusFormat": '{"switch_1": "$"}', "valueDesc": "{}",
                "valueType": "Boolean", "enumMappingMap": {}}]}}
        if path.endswith("/custom-type"):
            return {"success": True, "result": False}
        if path.endswith("/dp-report-types"):
            return {"success": True, "result": [{"dp_code": "switch_1", "report_type": "sum"}]}
        raise AssertionError(f"unexpected request {path}")


class FakePush:
    def __init__(self, api, home_ids, devices):
        self.device_ids = {device.id for device in devices}
        self.stopped = False
        FakePush.last = self

    def start(self):
        pass

    def stop(self):
        self.stopped = True

    def add_message_listener(self, listener):
        self.receive = listener


@pytest.fixture(autouse=True)
def no_real_push(monkeypatch):
    monkeypatch.setattr(sharing_manager, "SharingMQ", FakePush)


def session_on(fake: FakeTuya) -> Manager:
    session = Manager("client", "user", "terminal", "https://example.invalid", {})
    session.home_repository.api = fake
    session.device_repository.api = fake
    return session


def test_device_catalogue_matches_the_sdk_and_loads_in_parallel():
    sdk_fake, our_fake = FakeTuya(), FakeTuya()
    sdk_session = session_on(sdk_fake)
    started = time.monotonic()
    sdk_session.update_device_cache()
    sdk_seconds = time.monotonic() - started

    cloud = tuacasa.Cloud.__new__(tuacasa.Cloud)
    cloud.session = session_on(our_fake)
    started = time.monotonic()
    cloud.load_devices()
    our_seconds = time.monotonic() - started

    assert sorted(our_fake.paths) == sorted(sdk_fake.paths)
    assert [home.id for home in cloud.session.user_homes] == ["7"]
    assert set(cloud.session.device_map) == set(DEVICE_IDS)
    for identifier, expected in sdk_session.device_map.items():
        loaded = cloud.session.device_map[identifier]
        assert loaded.status == expected.status == {"switch_1": True}
        assert loaded.function.keys() == expected.function.keys()
        assert loaded.local_strategy == expected.local_strategy
        assert loaded.support_local is expected.support_local is True
        assert loaded.status_range["switch_1"].report_type == "sum"
    assert our_seconds < sdk_seconds / 3


def cloud_on(fake, tmp_path, monkeypatch, publish):
    monkeypatch.setattr("tuya_sharing.Manager", lambda *args: session_on(fake))
    tokens = tmp_path / "tokens.json"
    tokens.write_text(json.dumps({"userCode": "user", "terminalId": "terminal",
                                  "endpoint": "https://example.invalid", "token": {}}))
    return tuacasa.Cloud(tokens, publish)


def test_every_cloud_device_pushes_its_changes_also_after_a_rescan(tmp_path, monkeypatch):
    published = []
    cloud = cloud_on(FakeTuya(), tmp_path, monkeypatch, lambda *state: published.append(state))
    first = FakePush.last
    assert first.device_ids == set(DEVICE_IDS)

    monkeypatch.setattr(sys.modules[__name__], "DEVICE_IDS", [*DEVICE_IDS, "newcomer"])
    cloud.load_devices()
    assert first.stopped
    assert "newcomer" in FakePush.last.device_ids

    FakePush.last.receive({"protocol": 4, "data": {
        "devId": "newcomer", "status": [{"dpId": 1, "value": False}]}})
    assert published == [("newcomer", {"switch_1": False}, True, "cloud")]


def test_a_cloud_toggle_alternates_even_when_no_push_arrives(tmp_path, monkeypatch):
    fake, published = FakeTuya(), []
    cloud = cloud_on(fake, tmp_path, monkeypatch, lambda *state: published.append(state))
    press = {"cmd": "toggle", "code": "switch_1"}
    for _ in range(3):
        cloud.run_task("device00", press)
    assert [order["value"] for [order] in fake.orders] == [False, True, False]
    assert [values["switch_1"] for _, values, _, _ in published] == [False, True, False]


def test_a_refused_cloud_command_leaves_the_state_alone(tmp_path, monkeypatch):
    fake, published = FakeTuya(), []
    cloud = cloud_on(fake, tmp_path, monkeypatch, lambda *state: published.append(state))
    fake.refusal = RuntimeError("device is offline")
    with pytest.raises(RuntimeError):
        cloud.run_task("device00", {"cmd": "toggle", "code": "switch_1"})
    assert cloud.state_of("device00")[0] == {"switch_1": True}
    assert published == []


def test_a_cloud_push_never_overwrites_a_device_driven_locally(tmp_path, capsys):
    hub = hub_with(tmp_path, record("local", True, ip="192.0.2.5"), record("remote", False))
    hub.publish("local", {"switch_1": True}, True, "cloud")
    hub.publish("local", {"switch_1": False}, True, "lan")
    hub.publish("remote", {"switch_1": True}, True, "cloud")
    seen = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert [(event["target"], event["via"]) for event in seen] == [
        ("local", "lan"), ("remote", "cloud")]


def test_rescan_listens_to_the_network_while_the_cloud_loads(tmp_path, monkeypatch):
    def scan_lan():
        time.sleep(0.3)
        return {"device00": {"ip": "192.0.2.10", "version": "3.4"}}

    class SlowCloud:
        session = SimpleNamespace(device_map={"device00": CustomerDevice(
            id="device00", name="Lamp", local_key="key", category="dj", product_name="",
            online=True, sub=False, support_local=True, function={}, local_strategy={},
            status={})})

        def load_devices(self):
            time.sleep(0.3)

    monkeypatch.setattr(tuacasa, "scan_lan", scan_lan)
    hub = tuacasa.Hub(tmp_path)
    hub.cloud = SlowCloud()
    stale = hub.lan["device00"] = tuacasa.LanDevice(record("device00", True, ip="192.0.2.1"),
                                                    hub.publish)
    started = time.monotonic()
    hub.rediscover()
    assert time.monotonic() - started < 0.5
    assert hub.records["device00"]["onLan"] is True
    assert hub.records["device00"]["ip"] == "192.0.2.10"
    assert stale.stopping.is_set() and "device00" not in hub.lan


def record(identifier, on_lan, ip=None, online=True):
    return {"id": identifier, "name": identifier, "ip": ip, "version": "3.4" if on_lan else None,
            "localKey": "key", "category": "cz", "product": "", "online": online,
            "isSubDevice": False, "supportsLocal": True, "onLan": on_lan,
            "via": "lan" if on_lan else "cloud", "functions": ["switch_1"],
            "dpMap": {"1": "switch_1"}, "status": {}}


def hub_with(folder, *records):
    hub = tuacasa.Hub(folder)
    hub.records = {item["id"]: item for item in records}
    return hub


def test_a_device_seen_on_the_network_moves_there_when_its_key_works(tmp_path, monkeypatch):
    monkeypatch.setattr(tuacasa, "local_error", lambda record, seen: "")
    hub = hub_with(tmp_path, record("cloudlamp", False), record("hiddenlamp", False, online=False))
    assert [load["id"] for load in hub.loads()] == ["cloudlamp"]

    hub.absorb_scan({"cloudlamp": {"ip": "192.0.2.5", "version": "3.4"},
                     "hiddenlamp": {"ip": "192.0.2.6", "version": "3.3"}})

    assert {load["id"]: load["via"] for load in hub.loads()} == {"cloudlamp": "lan",
                                                               "hiddenlamp": "lan"}
    saved = json.loads((tmp_path / "devices.json").read_text(encoding="utf-8"))["devices"]
    assert {item["id"]: item["ip"] for item in saved if item["onLan"]} == {
        "cloudlamp": "192.0.2.5", "hiddenlamp": "192.0.2.6"}


def test_a_device_that_fails_the_probe_stays_on_the_cloud_and_is_reported_once(
        tmp_path, monkeypatch, capsys):
    errors = {"keyless": "914", "faraway": "901"}
    monkeypatch.setattr(tuacasa, "local_error", lambda record, seen: errors[record["id"]])
    hub = hub_with(tmp_path, record("keyless", False), record("faraway", False))
    for _ in range(2):
        hub.absorb_scan({"keyless": {"ip": "192.0.2.5", "version": "3.4"},
                         "faraway": {"ip": "192.0.2.6", "version": "3.4"}})
    assert hub.records["keyless"]["via"] == hub.records["faraway"]["via"] == "cloud"
    report = capsys.readouterr().err
    assert report.count("[keyless] on your network but refuses the saved key") == 1
    assert report.count("[faraway] announces 192.0.2.6 but does not answer there (901)") == 1
    assert not (tmp_path / "devices.json").exists()


def test_a_device_on_a_new_address_is_reconnected_without_probing(tmp_path, monkeypatch):
    def probe(record, seen):
        raise AssertionError("a device already on the network is not probed")

    monkeypatch.setattr(tuacasa, "local_error", probe)
    lamp = record("lamp", True, ip="192.0.2.5")
    hub = hub_with(tmp_path, lamp)
    current = hub.lan["lamp"] = tuacasa.LanDevice(lamp, hub.publish)
    hub.absorb_scan({"lamp": {"ip": "192.0.2.5", "version": "3.4"}})
    assert hub.lan["lamp"] is current and not current.stopping.is_set()

    hub.absorb_scan({"lamp": {"ip": "192.0.2.9", "version": "3.4"}})
    assert current.stopping.is_set() and "lamp" not in hub.lan
    assert hub.records["lamp"]["ip"] == "192.0.2.9"


class FakeLink:
    status_answer = {"dps": {"1": True}}
    set_answer = None

    def __init__(self, *args, **kwargs):
        self.socket = None
        self.closed = threading.Event()
        FakeLink.last = self

    def set_socketTimeout(self, seconds):
        pass

    def set_socketPersistent(self, persistent):
        pass

    def set_socketRetryLimit(self, limit):
        self.retry_limit = limit

    def set_value(self, dp, value):
        return self.set_answer

    def status(self):
        return self.status_answer

    def heartbeat(self, nowait=False):
        pass

    def close(self):
        self.closed.set()


def test_the_key_probe_needs_a_real_answer_and_hangs_up(monkeypatch):
    monkeypatch.setattr(tuacasa.tinytuya, "Device", FakeLink)
    seen = {"ip": "192.0.2.5", "version": "3.4"}
    assert tuacasa.local_error(record("lamp", False), seen) == ""
    assert FakeLink.last.closed.is_set()
    monkeypatch.setattr(FakeLink, "status_answer", {"Error": "Check device key", "Err": "914"})
    assert tuacasa.local_error(record("lamp", False), seen) == "914"
    assert FakeLink.last.closed.is_set()


def test_a_stopped_device_thread_ends_and_hangs_up(monkeypatch):
    monkeypatch.setattr(tuacasa.tinytuya, "Device", FakeLink)
    published = threading.Event()
    device = tuacasa.LanDevice(record("lamp", True, ip="192.0.2.5"),
                               lambda *args: published.set())
    device.start()
    assert published.wait(2)
    device.stop()
    device.join(2)
    assert not device.is_alive()
    assert FakeLink.last.closed.is_set()


def test_network_scans_take_turns(monkeypatch):
    running, overlaps = [], []

    def device_scan(*args, **kwargs):
        if running:
            overlaps.append(True)
        running.append(True)
        time.sleep(0.1)
        running.pop()
        return {}

    monkeypatch.setattr(tuacasa.tinytuya, "deviceScan", device_scan)
    threads = [threading.Thread(target=tuacasa.scan_lan) for _ in range(3)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert overlaps == []


def test_parallel_requests_wait_for_a_single_token_refresh():
    api = CustomerApi(CustomerTokenInfo({"t": 0, "expire_time": 0, "access_token": "stale",
                                         "refresh_token": "single-use"}),
                      "client", "user", "https://example.invalid", None)
    refreshes = []

    def get(path, params=None):
        refreshes.append(path)
        time.sleep(0.2)
        return {"success": True, "t": int(time.time() * 1000), "result": {
            "expireTime": 7200, "uid": "u", "accessToken": "fresh", "refreshToken": "next"}}

    api.get = get
    tuacasa.serialize_token_refresh(api)
    seen = []

    def request():
        api.refresh_access_token_if_need()
        seen.append(api.token_info.access_token)

    threads = [threading.Thread(target=request) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert refreshes == ["/v1.0/m/token/single-use"]
    assert seen == ["fresh"] * 8


UNREACHABLE = {"Error": "Network Error: Device Unreachable", "Err": "905", "Payload": None}


class OpenLink(FakeLink):
    def __init__(self, *args, **kwargs):
        super().__init__()
        self.both_ends = socket.socketpair()
        self.socket = self.both_ends[0]


def lan_device(monkeypatch, link=FakeLink, **answers):
    monkeypatch.setattr(tuacasa.tinytuya, "Device", link)
    for name, answer in answers.items():
        monkeypatch.setattr(FakeLink, name, answer)
    published, errors = queue.Queue(), queue.Queue()
    monkeypatch.setattr(tuacasa, "emit", lambda **fields: errors.put(fields))
    device = tuacasa.LanDevice(record("lamp", True, ip="192.0.2.5"),
                               lambda _, values, online, via: published.put((dict(values), online)))
    device.start()
    return device, published, errors


def test_a_press_on_a_device_that_does_not_answer_fails_at_once_and_is_not_kept(monkeypatch):
    device, published, errors = lan_device(monkeypatch, status_answer=UNREACHABLE)
    time.sleep(0.2)
    first_link = FakeLink.last
    device.request({"cmd": "toggle", "code": "switch_1"})
    failure = errors.get(timeout=2)
    assert failure["target"] == "lamp" and "905" in failure["message"]
    assert published.get(timeout=2) == ({}, False)
    assert device.requests.empty()
    assert FakeLink.last is not first_link and first_link.closed.is_set()
    assert FakeLink.last.retry_limit == 1

    second_link = FakeLink.last
    time.sleep(0.3)
    assert FakeLink.last is second_link and published.empty()
    device.stop()
    device.join(2)
    assert not device.is_alive()


def test_a_command_the_device_never_got_does_not_change_the_key(monkeypatch):
    device, published, errors = lan_device(monkeypatch, set_answer=UNREACHABLE)
    assert published.get(timeout=2) == ({"switch_1": True}, True)
    device.request({"cmd": "toggle", "code": "switch_1"})
    assert "905" in errors.get(timeout=2)["message"]
    assert device.state == {"switch_1": True}
    device.stop()
    device.join(2)


def test_an_unreadable_answer_on_an_open_connection_is_not_an_outage(monkeypatch):
    device, published, errors = lan_device(
        monkeypatch, link=OpenLink,
        status_answer={"Error": "Unexpected Payload", "Err": "904", "Payload": None})
    assert published.get(timeout=2) == ({}, True)
    assert device.failures == 0
    device.stop()
    device.join(2)


def test_a_command_acknowledged_without_a_state_moves_the_key(monkeypatch):
    device, published, errors = lan_device(monkeypatch)
    assert published.get(timeout=2) == ({"switch_1": True}, True)
    device.request({"cmd": "toggle", "code": "switch_1"})
    assert published.get(timeout=2) == ({"switch_1": False}, True)
    assert errors.empty()
    device.stop()
    device.join(2)


def test_sockets_whose_switch_has_no_number_are_listed_switched_and_saved(tmp_path, monkeypatch):
    def device(identifier, category, *functions):
        return {**record(identifier, False), "category": category, "functions": list(functions)}

    hub = hub_with(tmp_path, device("plainsocket", "cz", "switch", "countdown_1"),
                   device("wallswitch", "kg", "switch", "switch_1", "switch_2"),
                   device("heater", "qn", "switch"))
    assert [(load["name"], load["code"], load["kind"]) for load in hub.loads()] == [
        ("plainsocket", "switch", "onoff"),
        ("wallswitch — 1", "switch_1", "onoff"), ("wallswitch — 2", "switch_2", "onoff")]

    sent = {}
    monkeypatch.setattr(hub, "dispatch", lambda identifier, task: sent.update(
        {identifier: task["values"]}))
    hub.all_off()
    assert sent == {"plainsocket": {"switch": False},
                    "wallswitch": {"switch_1": False, "switch_2": False}}

    hub.cloud = SimpleNamespace(state_of=lambda identifier: ({"switch": True}, True))
    assert hub._snapshot() == {"plainsocket": {"switch": True}}


def declared(identifier, category, functions, status, **more):
    def specs(entries):
        return {code: SimpleNamespace(code=code, type=kind, values=json.dumps(values))
                for code, (kind, values) in entries.items()}

    return CustomerDevice(id=identifier, name=identifier, local_key="key", category=category,
                          product_name="", online=True, sub=False, support_local=True,
                          function=specs(functions), status_range=specs(status),
                          local_strategy={}, status={}, **more)


def thermostat():
    celsius = {"unit": "℃", "min": 50, "max": 350, "scale": 1, "step": 5}
    return declared("thermostat", "wk", {
        "switch": ("Boolean", {}), "temp_set": ("Integer", celsius),
        "upper_temp": ("Integer", celsius),
        "countdown_1": ("Integer", {"unit": "s", "min": 0, "max": 86400, "scale": 0}),
    }, {
        "switch": ("Boolean", {}), "temp_set": ("Integer", celsius),
        "temp_current": ("Integer", celsius), "upper_temp": ("Integer", celsius),
        "countdown_1": ("Integer", {"unit": "s", "min": 0, "max": 86400, "scale": 0}),
        "mode": ("Enum", {"range": ["auto", "manual"]}),
    })


def climate_sensor(**functions):
    return declared("climate", "wsdcg", functions, {
        "va_temperature": ("Integer", {"unit": "℃", "scale": "1"}),
        "va_humidity": ("Integer", {"unit": "%", "scale": "0"}),
        "battery_percentage": ("Integer", {"unit": "%", "scale": "0"}),
        "switch_hint": ("Integer", {"min": 0, "max": 9, "scale": 0})})


def test_readings_are_what_the_device_declares_with_a_unit():
    def summary(device):
        return [(item["code"], item["quantity"], item["unit"], item["decimals"])
                for item in tuacasa.readings_of(device)]

    assert summary(thermostat()) == [("temp_current", "temperature", "°C", 1),
                                     ("temp_set", "setpoint", "°C", 1),
                                     ("upper_temp", "", "°C", 1)]
    assert summary(climate_sensor()) == [("va_temperature", "temperature", "°C", 1),
                                         ("va_humidity", "humidity", "%", 0),
                                         ("battery_percentage", "battery", "%", 0)]


def test_mains_power_and_voltage_ignore_the_decimals_some_plugs_declare_wrong():
    plug = declared("plug", "cz", {}, {
        "cur_voltage": ("Integer", {"unit": "V", "scale": 0}),
        "cur_power": ("Integer", {"unit": "W", "scale": 0}),
        "cur_current": ("Integer", {"unit": "mA", "scale": 0}),
        "add_ele": ("Integer", {"unit": "kW·h", "scale": 3})})
    assert {item["code"]: (item["unit"], item["decimals"])
            for item in tuacasa.readings_of(plug)} == {
        "cur_power": ("W", 1), "cur_voltage": ("V", 1), "cur_current": ("mA", 0),
        "add_ele": ("kWh", 3)}


def test_a_device_with_an_unreadable_specification_does_not_stop_the_others():
    broken = climate_sensor()
    broken.status_range["va_temperature"].values = "not json"
    assert [item["code"] for item in tuacasa.readings_of(broken)] == [
        "va_humidity", "battery_percentage"]


def test_an_inventory_saved_before_1_2_learns_its_readings_without_a_rescan(tmp_path, capsys):
    old = {**record("thermostat", True, ip="192.0.2.5"), "category": "wk",
           "functions": ["switch", "temp_set"]}
    hub = hub_with(tmp_path, old)
    hub.announce()
    hub.cloud = SimpleNamespace(session=SimpleNamespace(
        device_map={"thermostat": thermostat(), "stranger": climate_sensor()}))
    hub.learn_readings()
    hub.announce()
    before, after = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert before["readings"] == [] and before["loads"] == after["loads"] == []
    assert [(item["id"], item["device"], item["via"], item["code"])
            for item in after["readings"]] == [
        ("thermostat", "thermostat", "lan", "temp_current"),
        ("thermostat", "thermostat", "lan", "temp_set"),
        ("thermostat", "thermostat", "lan", "upper_temp")]
    [saved] = json.loads((tmp_path / "devices.json").read_text(encoding="utf-8"))["devices"]
    assert [item["code"] for item in saved["readings"]] == ["temp_current", "temp_set", "upper_temp"]


def test_a_sensor_on_battery_stays_on_the_cloud_because_it_sleeps(tmp_path, monkeypatch):
    monkeypatch.setattr(tuacasa, "local_error", lambda record, seen: "")
    heard = {"climate": {"ip": "192.0.2.5", "version": "3.4"}}
    scan = SimpleNamespace(result=lambda: heard)

    def inventory_of(device):
        cloud = SimpleNamespace(session=SimpleNamespace(device_map={"climate": device}))
        return cloud, tuacasa.build_inventory(cloud, scan)

    cloud, [sensor] = inventory_of(climate_sensor(temp_unit_convert=("Enum", {})))
    assert (sensor["onLan"], sensor["via"]) == (False, "cloud")
    sensor["dpMap"] = {"1": "va_temperature"}
    hub = hub_with(tmp_path, sensor)
    hub.absorb_scan(heard)
    assert hub.records["climate"]["onLan"] is False

    hub.records["climate"].update(onLan=True, via="lan", readings=[])
    hub.cloud = cloud
    hub.learn_readings()
    assert (hub.records["climate"]["onLan"], hub.records["climate"]["via"]) == (False, "cloud")

    _, [lantern] = inventory_of(climate_sensor(switch_led=("Boolean", {})))
    assert (lantern["onLan"], lantern["via"]) == (True, "lan")
