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
| 7A 01 00 / 7C 01 | Additional history / config | Diagnostic candidates |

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

Other source-backed or previously observed commands: 01 clock sync (BCD local date/time), 05 04 display settings (brightness/orientation tested visually), 16 02 HR interval, 2C/36/38 02 flag monitoring settings, full 3A 03 02 temperature settings, 50 55 AA find ring, A1 04 04 raw stream and A1 02 stop, 1E 01/03/02 legacy realtime HR, 77 status/type sport controls (78 telemetry), 04 02 0A 50 4C phone name. Settings writes are individually confirmed; some require a read-back. Sport and legacy modes are prepared in the manual box, not automatically run. Power-off/reset and full-profile changes are reference only, not scanner actions.

Source: exact tagged [PulseLoopAndroid v2.13.0+97](https://github.com/foureight84/PulseLoopAndroid/tree/v2.13.0%2B97/app/src/main/java/com/pulseloop/ring), particularly ColmiProtocol, ColmiEncoder and ColmiDecoder; related references in the notices. No private logs are included.
