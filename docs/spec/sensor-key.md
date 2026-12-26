# Sensor key

A key that shows what a device measures and commands nothing.

## What can be shown

- Every number a device declares with a unit. There is no table of supported models, so a sensor
  nobody tested still appears.
- Numbers the owner can change stay out (timers, thresholds), except temperatures: what a
  thermostat is set to is worth seeing.
- States without a number (door open, motion, leak) are not readings and do not appear.
- Unit and decimals come from the device's specification. Mains power and voltage always take one
  decimal, because some plugs declare none and would show 1381 V.

## On the key

- One or two readings. The first is large, the second small below it, and they may come from
  different devices.
- Each has its own mark: nothing, an icon that follows the quantity, or a text of up to 12
  characters. A new key starts with no mark on the first and an icon on the second.
- Temperatures show `°` without the letter. From 100 up there are no decimals, from 10 up at most
  one. The decimal separator follows the interface language.
- The number always survives: a long value shrinks, and a long label loses lines.
- No value yet: a dash. Device out of touch: the last value, greyed, with "offline" under the label.
- The colour chosen by the owner replaces the colour of the marks and of the second reading.

## Pressing it

- A press asks the devices for their values again and switches nothing. If one does not answer, the
  key shows the Stream Deck's warning.

## Where the values come from

- Devices on the local network push changes and are read every 15 seconds.
- A device that reports a battery and has nothing to switch goes through the cloud even when it is
  heard on the network, because it sleeps between reports.
- After an update from a version without readings, they are learned when the cloud connects, with no
  rescan.
- Readings are listed for devices on the network, and for the others only if they were online at the
  last scan, as with loads.
- The activity log shows a reading once, when the key first gets it, and then stays quiet about it.
