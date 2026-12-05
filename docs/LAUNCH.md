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

Description, 224 of the 350 characters GitHub allows:

```text
Stream Deck plugin for devices on the Tuya® or Smart Life® platform: lights, sockets, wall switches, blinds and scenes, driven over your own network in about 100 ms, with live state on every key. Windows · pt/en/es · GPL-3.0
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
| Tag | `v1.0.1` |
| Title | `Tua Casa 1.0.1` |
| Asset | `dist/com.felipedrummond.tuacasa.streamDeckPlugin`, built by `npm run pack` from the tagged commit |

The version in the tag must match `Version` in the manifest (`1.0.1.0` — the Stream Deck
wants four digits). Each release's notes open with what changed since the one before, then
repeat the install steps and the feature list for whoever arrives for the first time.

Release notes:

```markdown
![Tua Casa: your home on the Stream Deck](https://raw.githubusercontent.com/ffapd1989/tuacasa/v1.0.1/docs/img/social-preview-en.png)

**New in 1.0.1:** the plugin icon now carries the name, "Tua Casa", so it is easy to spot in the Stream Deck app. Nothing else changes: installing it over 1.0.0 keeps your keys and your paired account.

## Install

1. Download **`com.felipedrummond.tuacasa.streamDeckPlugin`** below.
2. Double-click it, and let the Stream Deck app install it.
3. Drag a Tua Casa action onto a key. The panel asks for the user code from your Smart Life or Tuya Smart app and shows a QR code: scan it with the same app, and your devices appear in the list.

Python comes inside the package, so there is nothing else to install and no terminal to open.

## What it does

- **Light / socket**: on and off, with live state and the watts where the device measures them. Each gang of a wall switch gets its own key.
- **Blind**: open, close, stop, or move by a step. The key draws where the blind really is.
- **Scene**: run a scene from your app, or record what is on right now and replay it with a tap.
- **All off**: hold it to switch off everything it can reach.
- Commands go straight over your own network, in about 100 ms. Devices that refuse local connections fall back to the cloud on their own.

**Requirements:** Windows 10 or 11, Stream Deck 7.1 or later, devices already working in the Smart Life or Tuya Smart app, and the PC on the same network as them. What does not work, and why: [LIMITS.md](https://github.com/ffapd1989/tuacasa/blob/main/LIMITS.md).

---

Tuya®, Smart Life® and Tuya Smart® are registered trademarks of their respective owners; Tua Casa is not affiliated with them. Free and open source, GPL-3.0-or-later.
```

```powershell
gh release create v1.0.1 dist/com.felipedrummond.tuacasa.streamDeckPlugin `
  --title "Tua Casa 1.0.1" --notes-file <file with the notes above>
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

Written for people who use the Smart Life app and may never have seen a Stream Deck, so it
says what one is and what the plugin needs before anything else.

```text
Title: I put my Smart Life devices on physical buttons that show live state (free Stream Deck plugin, now on the Elgato Marketplace)

Body:
If you have a Windows PC on a desk and an Elgato Stream Deck (the small keypad where every key is a tiny screen), this might be useful to you. I wrote a free plugin that turns its keys into switches for the devices already in your Smart Life app, and it just went live on the Elgato Marketplace.

I built it because I was tired of unlocking my phone and waiting for the app to load just to turn on a lamp.

What you get:

- One key per device, or per gang of a wall switch. A 3-gang switch becomes three keys, each with its own name.
- Live state on the key: lit when the light is on, the watts when the plug measures them. If someone switches it from the app, the key updates within seconds.
- Speed: commands go over your home network straight to the device, about 100 ms per press, instead of a trip through the cloud. Devices that refuse local control use the cloud on their own.
- Blinds and curtain motors: open, close, stop or move by a step, and the key shows the position.
- Your Tap-to-Run scenes on a key, or record what's on right now and replay it with a tap.
- All off: hold the key and everything it can reach switches off.

Setup happens inside the Stream Deck app. In Smart Life, go to Me → ⚙ → Account and Security → User Code, type that code into the plugin's panel, and scan the QR code it shows with the Smart Life app. Your devices show up in a list. No Tuya developer account, no terminal, and the Smart Life app keeps working as before.

What you need: Windows 10 or 11, a Stream Deck with the Stream Deck app 7.1 or later, and the PC on the same network as your devices.

It's an independent, free and open-source project (GPL-3.0), not made by Tuya or Smart Life.

Marketplace: https://marketplace.elgato.com/product/tua-casa-6cea9a78-5744-491b-886a-fbcbb99b672a
Source and known limits: https://github.com/ffapd1989/tuacasa

If you also control your devices locally with Home Assistant, check LIMITS.md first: each device accepts only one local connection at a time.

If you try it, tell me which devices worked and which didn't. Happy to help with pairing in the comments.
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
