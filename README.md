# Smart Ring (R11)

Newson's Electronics — health tracking and Bluetooth LE reverse-engineering tools for R11C-family smart rings.

- **Health app V18:** [Open the app](https://newsonselectronics.github.io/Smart-Ring/). The homepage redirects to the existing installable PWA at `app/`, preserving its settings and installed shortcut.
- **Command tester V8:** [Open tester.html](https://newsonselectronics.github.io/Smart-Ring/tester.html). The tester remains a separate development tool.
- **Android V9 test APK:** [Download Smart Ring V9](https://github.com/NewsonsElectronics/Smart-Ring/raw/refs/heads/main/android/Smart-Ring-R11-V9.apk) · [V9 source](android/Smart-Ring-R11-V9-Source.zip). Install over V2–V8 to retain local data. Native local Ollama connection, 12/24-hour display settings, APP Sync and HRV on/off, with V8 sleep and full history updates. Mocked tests passed; physical APK testing pending. [Prior V7](android/Smart-Ring-R11-V7.apk) · [V6](android/Smart-Ring-R11-V6.apk).
- **Earlier native Android V1:** [Releases](https://github.com/NewsonsElectronics/Smart-Ring/releases) · [native source adaptation](native/README.md).

Git history tracks approved revisions.

## Getting started

1. Disconnect other ring apps (QRing, PulseLoop) and enable Bluetooth.
2. Open tester.html in a Web Bluetooth-compatible browser, such as Chrome on Android. If local-file Bluetooth is unavailable, serve the files from a trusted HTTPS origin or localhost. OneDrive preview may not provide Bluetooth access.
3. Press Connect and select your R11C ring.
4. Test individual commands, inspect the response, and export the diagnostic log for private analysis. Run All is intended for read-only presets.

The tester reads battery, device identity, history and settings, including QRing 1.0.1.191 battery-saving and HRV interval commands. It also provides individual live measurements, display and monitoring settings, and raw command diagnostics. The firmware debugger inspects local BIN headers, checks SHA-256 and decodes captured OTA frames offline. It does not transmit OTA frames. Do not send unknown commands or flash an unmatched BIN.

See [Command reference](COMMANDS.md) for packet formats and verification status. This is a personal electronics research tool, not medical software. Readings and derived values are provisional unless independently validated.

## Credits

Protocol references include [PulseLoopAndroid](https://github.com/foureight84/PulseLoopAndroid/tree/v2.13.0%2B97), [PulseLoopiOS](https://github.com/saksham2001/PulseLoopiOS), and [colmi_r02_client](https://github.com/tahnok/colmi_r02_client). See [third-party notices](THIRD_PARTY_NOTICES.md). The project's own publication license has not been chosen yet. Upstream attribution is retained.
