<p align="center"><img src="website/assets/logo.svg" width="96" height="96" alt="MyIDM logo"></p>

<h1 align="center">MyIDM</h1>
<p align="center">Free download manager for Windows and Android — multi-connection downloads, resume, browser capture, video streams, torrents.</p>

<p align="center">
  <a href="https://github.com/kanharaghuwanshi/myidm/releases/latest"><b>Download the latest release</b></a> ·
  <a href="https://myidm.vercel.app">Website</a>
</p>

<p align="center"><img src="website/assets/screens/main-light.webp" width="820" alt="MyIDM main window"></p>

This repository holds the **releases** (Windows installer and portable zip, Android APK, browser extension zip) and the **website** of MyIDM.
The source code lives in two repositories:

| Part | Repository |
|---|---|
| App for Windows and Android (Kotlin / Compose) | [kanharaghuwanshi/ab-download-manager](https://github.com/kanharaghuwanshi/ab-download-manager) |
| Chrome / Edge extension | [kanharaghuwanshi/ab-download-manager-browser-integration](https://github.com/kanharaghuwanshi/ab-download-manager-browser-integration) |

## Features
- Multi-connection downloads (default 8, up to 256) with dynamic part splitting and crash-safe resume
- Automatic retry on network loss; size/ETag checks before resuming
- Chrome / Edge extension: catches downloads, context menus, never loses a file when the app is closed
- Video grabber: HLS and DASH with quality/audio choice, AES-128, FFmpeg merge (no DRM)
- yt-dlp downloads for video sites (installed and updated by the app)
- Torrents and magnet links (aria2): file selection, seeding limits, extra trackers
- Queues, scheduler, "when done" (shut down / sleep / hibernate / exit), speed limiter, categories
- Checksum verification, mirrors, refresh expired links
- After-download actions: extract archives, convert media, run a command
- Control from your phone on the same Wi-Fi (QR pairing)

## Install
1. Download `MyIDM_<version>_windows_x64.exe` from [Releases](https://github.com/kanharaghuwanshi/myidm/releases).
2. Run it. SmartScreen may warn because the installer is not code-signed: *More info* → *Run anyway*.
3. Next → I Agree → Install. It installs per user (no admin) into `%LOCALAPPDATA%\MyIDM`.
4. Browser extension: Start menu → MyIDM → **Browser Extension Folder**, then in `chrome://extensions` / `edge://extensions`
   turn on Developer mode → **Load unpacked** → choose the `chrome` folder.

Verify a download: `Get-FileHash .\MyIDM_<version>_windows_x64.exe` and compare with `SHA256SUMS.txt` in the release.

## Website
Static site, deployed on Vercel from [`website/`](website) (no build step there). Pages are generated from
[`site/`](site): `layout.html` (header, footer, theme), `pages/*.html` and `release.json` (version, file names, sizes,
SHA-256). After editing a page or making a release:

```
python site/build.py
```

Local preview with clean URLs (`/download` → `download.html`): any static server that does that, or open the `.html` files.

## Credits and licence
MyIDM is a fork of [AB Download Manager](https://github.com/amir1376/ab-download-manager) by AmirHossein Abdolmotallebi and is not
made or endorsed by the AB team. Licensed under the Apache License 2.0 (see [LICENSE](LICENSE)).
