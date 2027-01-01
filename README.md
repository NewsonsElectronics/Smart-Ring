# Smart Ring

Newson's Electronics — a browser-based Bluetooth LE command tester for R11C-family smart rings.

**Current tester:** V7 (1 January 2027). The stable entry point is [index.html](index.html). No separate versioned HTML files are needed; Git history tracks approved revisions.

## Getting started

1. Disconnect other ring apps (QRing, PulseLoop) and enable Bluetooth.
2. Open index.html in a Web Bluetooth-compatible browser, such as Chrome on Android. If local-file Bluetooth is unavailable, serve the files from a trusted HTTPS origin or localhost. OneDrive preview may not provide Bluetooth access.
3. Press Connect and select your R11C ring.
4. Test individual commands, inspect the response, and export the diagnostic log for private analysis. Run All is intended for read-only presets.

The tester reads battery, device identity, history and settings; it also provides individual live measurements, display and monitoring settings, and raw command diagnostics. It does not automatically upload firmware. Do not send unknown commands or flash an unmatched BIN.

See [Command reference](COMMANDS.md) for packet formats and verification status. This is a personal electronics research tool, not medical software. Readings and derived values are provisional unless independently validated.

## Repository workflow

Copy the entire **Smart Ring** folder to the local GitHub projects directory. In GitHub Desktop, add/create a repository from this folder, review the files, commit and publish it under your own account (private recommended during development). Use Fetch/Pull to synchronize later updates. Do not add private capture logs, personal data, API keys or downloaded firmware.

## Credits

Protocol references include [PulseLoopAndroid](https://github.com/foureight84/PulseLoopAndroid/tree/v2.13.0%2B97), [PulseLoopiOS](https://github.com/saksham2001/PulseLoopiOS), and [colmi_r02_client](https://github.com/tahnok/colmi_r02_client). See [third-party notices](THIRD_PARTY_NOTICES.md). The project's own publication license has not been chosen yet; keep this repository private until reviewed.
