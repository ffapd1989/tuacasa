*Language: **English** · [Português](LAUNCH.pt-BR.md)*

# Launch kit

Everything that goes on GitHub and out into the world for a release, ready to paste: the
repository's shop window, the release, and the posts that point people at it. The Elgato
Marketplace listing has its own file, [marketplace/LISTING.md](marketplace/LISTING.md).

The pictures are generated, not hand-made: `npm run promo` (in `streamdeck-plugin/`)
redraws them from the same functions that draw the physical key. If the keys change, run it
again.

## Repository settings

| Field | Value |
|---|---|
| Visibility | Public |
| Description | see below |
| Website | `https://marketplace.elgato.com/product/tua-casa-6cea9a78-5744-491b-886a-fbcbb99b672a` |
| Topics | `stream-deck` `streamdeck-plugin` `elgato` `tuya` `smart-life` `smart-home` `home-automation` `local-control` `windows` |
| Social preview | [img/social-preview-en.png](img/social-preview-en.png) — 1280×640 |
| Issues | on |
| Private vulnerability reporting | on — [SECURITY.md](../SECURITY.md) sends people to that button, and it does not exist until this is enabled |

Description, 233 of the 350 characters GitHub allows:

```text
Stream Deck plugin for devices on the Tuya® or Smart Life® platform: lights, sockets, wall switches, blinds, sensors and scenes, driven over your own network in about 100 ms, with live state on every key. Windows · pt/en/es · GPL-3.0
```

The social preview can only be uploaded by hand: *Settings → General → Social preview →
Edit*. Everything else in the table can be set from a terminal:

```powershell
gh repo edit ffapd1989/tuacasa --visibility public --accept-visibility-change-consequences `
  --homepage "https://marketplace.elgato.com/product/tua-casa-6cea9a78-5744-491b-886a-fbcbb99b672a" `
  --add-topic stream-deck,streamdeck-plugin,elgato,tuya,smart-life,smart-home,home-automation,local-control,windows
gh api -X PUT repos/ffapd1989/tuacasa/private-vulnerability-reporting
```

## The release

| Field | Value |
|---|---|
| Tag | `v1.2.0` |
| Title | `Tua Casa 1.2.0` |
| Asset | `dist/com.felipedrummond.tuacasa.streamDeckPlugin`, built by `npm run pack` from the tagged commit |

The version in the tag must match `Version` in the manifest (`1.2.0.0` — the Stream Deck
wants four digits). Each release's notes open with what changed since the one before, then
repeat the install steps and the feature list for whoever arrives for the first time. The
full history is in [CHANGELOG.md](../CHANGELOG.md).

Release notes:

```markdown
![Tua Casa: your home on the Stream Deck](https://raw.githubusercontent.com/ffapd1989/tuacasa/v1.2.0/docs/img/social-preview-en.png)

**New in 1.2.0:** a **Sensor** key that shows one or two readings, live: temperature, humidity, battery, power and anything else a device measures. A thermostat shows the temperature it reads and the one it is set to. The key only shows, it never switches anything. Keys also recover on their own if the plugin's background process restarts. Coming from 1.1.0, you also get the fixes of 1.1.1 for devices that go through the cloud or stop answering. Installing it over an earlier version keeps your keys and your paired account, with nothing to rescan. Everything that changed: [CHANGELOG.md](https://github.com/ffapd1989/tuacasa/blob/main/CHANGELOG.md).

## Install

1. Download **`com.felipedrummond.tuacasa.streamDeckPlugin`** below.
2. Double-click it, and let the Stream Deck app install it.
3. Drag a Tua Casa action onto a key. The panel asks for the user code from your Smart Life or Tuya Smart app and shows a QR code: scan it with the same app, and your devices appear in the list.

Python comes inside the package, so there is nothing else to install and no terminal to open.

## What it does

- **Light / socket**: on and off, with live state and the watts where the device measures them. Each gang of a wall switch gets its own key.
- **Blind**: open, close, stop, or move by a step. The key draws where the blind really is.
- **Sensor**: one or two live readings, from temperature and humidity to battery and power.
- **Scene**: run a scene from your app, or record what is on right now and replay it with a tap.
- **All off**: hold it to switch off everything it can reach.
- Commands go straight over your own network, in about 100 ms. Devices the plugin does not find there go through the cloud, and those that turn up later move to the network on their own.

**Requirements:** Windows 10 or 11, Stream Deck 7.1 or later, devices already working in the Smart Life or Tuya Smart app, and the PC on the same network as them. What does not work, and why: [LIMITS.md](https://github.com/ffapd1989/tuacasa/blob/main/LIMITS.md).

---

Tuya®, Smart Life® and Tuya Smart® are registered trademarks of their respective owners; Tua Casa is not affiliated with them. Free and open source, GPL-3.0-or-later.
```

```powershell
gh release create v1.2.0 dist/com.felipedrummond.tuacasa.streamDeckPlugin `
  --title "Tua Casa 1.2.0" --notes-file <file with the notes above>
```

## Announcement posts

Read each community's self-promotion rules before posting; some want a flair, some a ratio
of other activity. Attach the social preview, or better, the demo video below.

**Reddit — r/StreamDeck**

```text
Title: My free plugin for Tuya / Smart Life devices is now on the Elgato Marketplace: local control, about 100 ms per press, live state on the keys

Body:
My house runs on cheap Tuya-based switches, sockets and blind motors, the kind you pair with the Smart Life app. I got tired of unlocking my phone to turn on a lamp, so I wrote a Stream Deck plugin for them. It just went live on the Elgato Marketplace, so it's a one-click install now.

What a key can do:

- Lights and sockets: on and off, with live state. The key lights up when the light is on and shows the watts if the socket measures them. Switch it from the phone and the key catches up within seconds.
- Each gang of a wall switch gets its own key, so a 4-gang switch becomes four keys, each with its own name.
- Blinds: open, close, stop, or move by a step you choose. The key draws the blind where it really is.
- Scenes: run one you built in the app, or record what's on right now and replay it with a tap.
- All off: you have to hold it. A stray tap does nothing.

Commands go straight over your own network. Keeping one connection open per device took a press from 404 ms to 101 ms in my house. Devices that refuse local control fall back to the cloud on their own, and the key shows a small blue dot when that happens.

Pairing happens inside the Stream Deck panel: type the user code from the Smart Life app, scan a QR code with the same app, done. No terminal, no Tuya developer account, and Python ships inside the plugin.

Windows only. Free and open source (GPL-3.0). The interface speaks English, Portuguese and Spanish, and you can pick font, size, icon and colour per key.

Marketplace: https://marketplace.elgato.com/product/tua-casa-6cea9a78-5744-491b-886a-fbcbb99b672a
Source: https://github.com/ffapd1989/tuacasa

If you already run Home Assistant with local Tuya control, read LIMITS.md first: each device accepts one local connection at a time, and the pairing borrows the app identity Tuya issued to Home Assistant's integration.

I'd love to hear which devices work for you and which don't.
```

**Reddit — r/homeautomation or r/smarthome**

```text
Title: Local control of Tuya / Smart Life devices from an Elgato Stream Deck (open source)

Body:
Tua Casa is a Stream Deck plugin that keeps a persistent local connection to each Tuya device, so a press takes about 100 ms instead of a round trip through the cloud (404 ms median with a new connection per command, 101 ms with the connection held open, measured on a real house). Devices push their own state changes, so the keys stay in sync with the phone. Anything that refuses local control falls back to the account session.

Pairing uses the same user-code + QR flow as Home Assistant's Tuya integration, done entirely inside the Stream Deck panel.

Elgato Marketplace: https://marketplace.elgato.com/product/tua-casa-6cea9a78-5744-491b-886a-fbcbb99b672a
Source: https://github.com/ffapd1989/tuacasa (GPL-3.0, Windows)
```

**Reddit — r/smartlife**

Short and personal on purpose: the reader knows what a Stream Deck is and only wants to know
what the plugin does with the Smart Life devices.

```text
Title: Made a free Stream Deck plugin for Smart Life devices, and it's now on the Elgato Marketplace

Body:
Hey everyone!

I made a Stream Deck plugin to put my Smart Life stuff on the keys, and it just got approved on the Elgato Marketplace, so I figured some of you might like it.

It handles lights, plugs, wall switches, blinds and your Tap-to-Run scenes. Commands go over the local network, about 100 ms per press, and fall back to the cloud when a device won't talk locally. Every key shows the live state, even the watts on plugs that measure them. Pairing is just your Smart Life user code and a QR scan, no developer account needed.

It's Windows only, free and open source (GPL-3.0). Just a side project of mine, not affiliated with Tuya or Smart Life.

Marketplace: https://marketplace.elgato.com/product/tua-casa-6cea9a78-5744-491b-886a-fbcbb99b672a
Source: https://github.com/ffapd1989/tuacasa

If you give it a try, let me know how it goes with your devices. Happy to help in the comments!
```

**Reddit in Portuguese, and LinkedIn** — in [LAUNCH.pt-BR.md](LAUNCH.pt-BR.md#posts-de-divulgação).

## Demo video

It is what makes a post land, and the Marketplace listing uses the same footage
([marketplace/LISTING.md](marketplace/LISTING.md#demo-video)). A real key driving a real
device is the one thing the generated pictures cannot show.

- 30 to 60 seconds, MP4, 1920×1080, or a GIF under 10 MB for the README
- Film the Deck and the room in the same shot, so a press and a lamp lighting up are one
  event on screen

Shots, in order:

1. A tap on a **Light** key: the lamp in the room turns on and the key lights up.
2. The same lamp switched off **from the phone**: the key goes dark on its own, seconds
   later.
3. A **Blind** key nudged twice: the blind moves, and the drawing on the key follows it.
4. **All off** held down: everything goes dark.
5. The panel, briefly: the device list and the icon gallery.

What a recording must not show: the user code, the QR, device IDs or local keys from the
Activity log, and anything on screen that says where the house is.

## Before announcing

- [ ] Every commit for the release pushed to `main`
- [ ] Repository public, description, website and topics set, private vulnerability
      reporting on (the commands above)
- [ ] Social preview uploaded by hand
- [ ] `npm run pack` on the tagged commit, and the release created with that file
- [ ] Installed from the release on a machine that is not the author's, with no Python
      and no Node, following only the README: download, double-click, pair, press a key.
      This is the check that catches a step that works only because the author's machine
      already had something
- [ ] The README's download badge resolves (it reads the latest release, so it only works
      once the repository is public)
