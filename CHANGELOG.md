*Language: **English** · [Português](CHANGELOG.pt-BR.md)*

# Changelog

## 1.2.0 — not released yet

**New**

- A **Sensor** key shows one or two readings, live: temperature, humidity, battery, watts,
  volts and anything else a device measures and declares with a unit. A thermostat shows the
  temperature it reads and the one it is set to. Each reading can stand alone, carry an icon
  or carry a text of yours, and the second may come from another device.
- The key only shows. Tapping it reads the values again and switches nothing.
- There is nothing to rescan after updating: the readings of the devices you already have
  appear about ten seconds after the plugin starts.

**Fixed**

- If the plugin's background process stopped and came back, every key stayed frozen on its
  last picture until you changed page. Keys now follow their devices again on their own.

**Good to know**

- Sensors on battery sleep and report from time to time, so their keys go through the cloud
  and change only when the sensor wakes. [LIMITS.md](LIMITS.md) explains.

## 1.1.1 — 2026-12-26

**Fixed**

- A device that goes through the cloud could be switched off from its key but not back on, or
  the other way around, until the next rescan. Each press now does the opposite of the last.
- Changes made in the Smart Life app, or on the device itself, now reach the keys of devices
  that go through the cloud.
- A press on a device that does not answer on your network waited for minutes, and the key
  could show it as switched anyway. The key now warns within seconds, stays as it was, and
  the press is not carried out later, when nobody expects it.
- A device that stopped answering was contacted several times a minute, without end. The
  plugin now waits longer after each failure, up to about three minutes, and tries at once
  when you press the key.
- Some sockets and wall switches never appeared in the list, because they call their on/off
  `switch` instead of `switch_1`. They do now, and **All off** switches them off too.

## 1.1.0 — 2026-12-15

**New**

- Devices that turn up on your network move to it on their own, with no *Rescan network*:
  one the last scan missed, one that was switched off during pairing, one the router moved
  to a new address. The plugin listens for 18 seconds when it starts and every five minutes
  after, and moves a device only once it accepts the key saved for it.

**Faster**

- *Rescan network* takes about 20 seconds instead of about a minute.
- After the computer starts, devices that go through the cloud and the scenes from your app
  are ready in about 10 seconds instead of about 40.

**Fixed**

- After a rescan, a device on a new address came back only once the plugin restarted.

**Good to know**

- Windows lets only one program at a time listen for Tuya devices on the network. Another
  local Tuya tool on the same computer, such as Home Assistant, now takes turns with the
  plugin. [LIMITS.md](LIMITS.md) explains.
- [LIMITS.md](LIMITS.md) no longer says that a device rejecting its key switches to the
  cloud on its own. It does not, yet: its key shows no answer until you re-pair the device
  in the app and rescan.

## 1.0.1 — 2026-11-21

- The plugin icon carries the name, "Tua Casa", so it is easy to spot in the Stream Deck app.

## 1.0.0 — 2026-11-08

- First release: lights, sockets, wall switches, blinds and scenes from devices on the
  Tuya® or Smart Life® platform, over your own network, with live state on every key.
