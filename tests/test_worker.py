import sys
import threading
import time
from pathlib import Path
from types import SimpleNamespace

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "streamdeck-plugin"
                       / "com.felipedrummond.tuacasa.sdPlugin" / "worker"))

import tuacasa
from tuya_sharing import CustomerDevice, Manager
from tuya_sharing.customerapi import CustomerApi, CustomerTokenInfo

SECONDS_PER_REQUEST = 0.02
DEVICE_IDS = [f"device{number:02d}" for number in range(16)]


class FakeTuya:
    def __init__(self) -> None:
        self.paths = []
        self.lock = threading.Lock()

    def get(self, path, params=None):
        time.sleep(SECONDS_PER_REQUEST)
        with self.lock:
            self.paths.append(path)
        if path == "/v1.0/m/life/users/homes":
            return {"success": True, "result": [{"ownerId": 7, "name": "Home"}]}
        if path == "/v1.0/m/life/ha/home/devices":
            return {"success": True, "result": [
                {"id": identifier, "name": identifier,
                 "status": [{"code": "switch_1", "value": True}]}
                for identifier in DEVICE_IDS]}
        if path.endswith("/specifications"):
            return {"success": True, "result": {
                "functions": [{"code": "switch_1", "type": "Boolean", "values": "{}"}],
                "status": [{"code": "switch_1", "type": "Boolean", "values": "{}"}]}}
        if path.endswith("/status"):
            return {"success": True, "result": {"productKey": "p", "dpStatusRelationDTOS": [{
                "supportLocal": True, "dpId": 1, "valueConvert": "default",
                "statusCode": "switch_1", "statusFormat": "{}", "valueDesc": "{}",
                "valueType": "Boolean", "enumMappingMap": {}}]}}
        if path.endswith("/custom-type"):
            return {"success": True, "result": False}
        if path.endswith("/dp-report-types"):
            return {"success": True, "result": [{"dp_code": "switch_1", "report_type": "sum"}]}
        raise AssertionError(f"unexpected request {path}")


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
    started = time.monotonic()
    hub.rediscover()
    assert time.monotonic() - started < 0.5
    assert hub.records["device00"]["onLan"] is True
    assert hub.records["device00"]["ip"] == "192.0.2.10"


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
