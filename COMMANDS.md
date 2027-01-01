# R11C command reference

Target family: RT11C_V1.0; observed firmware RT11C_1.00.20_260714. Do not assume RT11CR firmware is compatible.

## Bluetooth framing

| Channel | Service UUID | Write | Notify |
|---|---|---|---|
| UART | 6e40fff0-b5a3-f393-e0a9-e50e24dcca9e | 6e400002-b5a3-f393-e0a9-e50e24dcca9e | 6e400003-b5a3-f393-e0a9-e50e24dcca9e |
| Bulk | de5bf728-d711-4e47-af26-65e3012a5dc7 | de5bf72a-d711-4e47-af26-65e3012a5dc7 | de5bf729-d711-4e47-af26-65e3012a5dc7 |

UART is 16 bytes: command, up to 14 data bytes, then the modulo-256 sum of the first 15 bytes. Bulk frames use BC, action, little-endian payload length, little-endian CRC16/MODBUS of payload, then payload. The manual command box pads UART frames and calculates the checksum.

## Read commands and observations

| Command prefix | Function | Status |
|---|---|---|
| 03 | Battery percent | Physically verified |
| GATT 180A / 2A27 / 2A26 | Hardware / firmware revision | Physically verified |
| 15 + little-endian wall-midnight epoch | Heart rate history | Plausible samples; date interpretation provisional |
| 37 + day offset | Stress | Plausible history |
| 39 + day offset | HRV | Plausible history |
| 43 day 0F 00 5F 01 | Activity history | Matching frames |
| 48 | Activity totals | Matching response; decode pending |
| BC 27 01 00 FF 00 FF | Legacy sleep | CRC-valid frame |
| BC 27 02 00 81 80 FF 01 | PulseLoop sleep | Source-backed; needs R11C test |
| BC 2A 01 00 FF 00 FF | Oxygen history | CRC-valid frame |
| BC 25 + CRC + 06 | Temperature history, six days | Source-backed; needs test |
| BC 77 + CRC + day / packet 0 | Interval temperature | Only if 3C capability indicates support |
| 16 01 | Heart rate settings | Read verified |
| 2C 01 / 36 01 / 38 01 | Oxygen / stress / HRV settings | Matching replies |
| 3A 03 01 | Temperature monitoring setting | Matching read-back |
| 21 01 | Activity goals | Matching frame |
| 3B 01 00 / 01 / 02 | Touch / gesture settings | Matching replies |
| 3C | Capabilities | Matching frame; PulseLoop decodes full-frame byte 2 bit 3 and byte 9 bit 7 |
| 05 03 | Display settings | Physically verified |
| C7 01 0F 01 | Sensor identity | Physically read 0x44, exact part unverified |
| C7 01 26 01 | Raw sensor register | Read verified, units provisional |
| C7 01 0D 02 | Candidate 12-bit temperature | Needs test |
| 7C 01 | Configuration | Diagnostic candidate |

## Live measurements

The prior 69 type 01 starts for HR, oxygen, stress and HRV produced plausible values. V7 also includes the PulseLoop packet forms (source-backed, not every exact variant tested physically).

| Start prefix | Metric | Stop prefix |
|---|---|---|
| 69 01 00 | Heart rate | 6A 01 last-value 00 |
| 69 03 25 | Oxygen | 6A 03 00 00 |
| 69 08 25 | Stress | 6A 08 last-value 00 |
| 69 0A 25 | HRV | 6A 0A last-value 00 |
| 69 0B 25 | Temperature | 6A 0B 00 00 |

Use 6A (not 69 xx 04). A 6A 03 response and stream cessation were observed on the target. Temperature raw values use the related-ring candidate conversion 20 + raw/10 °C; this remains unverified. Zero is warm-up, not a reading.

Other source-backed or previously observed commands: 01 clock sync (BCD local date/time), 05 04 display settings (brightness/orientation tested visually), 16 02 HR interval, 2C/36 02 flag monitoring settings and the gated extended 38 HRV setting, full 3A 03 02 temperature settings, 50 55 AA find ring, A1 04 04 raw stream and A1 02 stop, 1E 01/03/02 legacy realtime HR, 77 status/type sport controls (78 telemetry), 04 02 0A 50 4C phone name. Settings writes are individually confirmed; some require a read-back. Sport and legacy modes are prepared in the manual box, not automatically run. Power-off/reset and full-profile changes are reference only, not scanner actions.

Source: exact tagged [PulseLoopAndroid v2.13.0+97](https://github.com/foureight84/PulseLoopAndroid/tree/v2.13.0%2B97/app/src/main/java/com/pulseloop/ring), particularly ColmiProtocol, ColmiEncoder and ColmiDecoder; related references in the notices. No private logs are included.

## V8: QRing 1.0.1.191 additions

These behavioral packet formats were independently identified by static analysis of the user-supplied QRing APK. The shared SDK supports multiple models; they are not new physical test results. Bulk rows show action and payload (the tester builds the length and CRC).

| Command | Function / restriction |
|---|---|
| `76 00` | Battery-saving state |
| `76 01 01` / `76 01 00` | Enable / disable battery saving, read-back required; actual effects unknown |
| `38 01` | HRV configuration, flag and interval support marker |
| `38 02 flag 0A interval 00 00 00` | HRV interval; 60 min uses hex `60`; write only when support marker is present |
| `3C` | Capability flags; full UART frame byte 4 bit 0 skin temperature; byte 5 bit 5 RT11; byte 8 bits 2/3/7 oxygen, HR, temperature-interval modification; byte 9 bit 7 interval temperature |
| `BC 75` + day/page | Interval HR, capability gated |
| `BC 5F` + day/page | Interval oxygen, capability gated |
| `BC 77` + day/page | Interval temperature, capability gated |
| `BC 2A` + day selector | Narrow oxygen history request; selector semantics provisional |
| `BC 27` + `00 01` / `FF 01` | Recent / full sleep; passive `BC 3E` nap replies logged |
| `BC 28` / `BC 49` + `FF` | Manual HR / oxygen history |
| `2C 02 flag extra` / `3A type ...` | Extended settings; unknown fields reference only |
| `BC 4B` | Abnormal reset diagnostics; reference only |
| `7A` / `7B` | Worship-related SDK commands; not extra health history |
| `08 01` | Power off; reference only |

### Firmware debugger

The official OTA bulk actions are `BC 01` start, `02` metadata, `03` data transfer, `04` verify and `05` finish. Captured packets can be interpreted offline with CRC checks and response status codes (00 OK, 01 size, 02 content, 03 command status, 04 format, 05 internal error, 06 low battery). The tester does not initiate OTA or query the update server. It inspects BIN wrapper fields, byte-sum, SHA-256 and hex bytes locally; none of these establishes bootloader acceptance. Check actual ring hardware revision. No third-party APK, firmware binary, or private capture is included in V8.

## V9: R11C physical tests

- `0A 01` reads time format and associated profile fields. Reply byte 2: `00` = 24-hour, `01` = 12-hour. Both modes verified on the R11C. To write, use `0A 02` with the selected flag and preserve all unrelated profile bytes from a fresh read; verify with another `0A 01` read. Do not paste another user's profile or assume defaults.
- The tested R11C replied to `38 01` with monitoring enabled but interval-support marker `00`. An extended 30-minute write was acknowledged but subsequent readback was unchanged. HRV on/off remains available; V9 removes the unsupported interval slider and linked intervals.
- `3C` reply did not advertise independent oxygen or temperature interval modification. `2C 01` and `3A 03 01` still replied, confirming the monitoring setting read paths. No native interval capability is claimed.
- Manufacturer firmware metadata request returned HTTP 401 (Signature v2 headers required). No update status or firmware download was returned. No vendor signing credentials, private logs, or firmware images are included.
