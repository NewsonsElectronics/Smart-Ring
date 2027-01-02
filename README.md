# I Hacked My Smart Ring, So Can You

**Newson's Electronics | R11C Smart Ring**

<img src="hardware/images/r11c-ring.jpg" alt="R11C Smart Ring" width="480"> <img src="software/images/Smart%20Ring%20Home%20V9.png" alt="New Smart Ring app" width="205">

I recently bought an inexpensive R11C smart ring. These rings often contain capable hardware, but the original app doesn't always make use of everything the hardware can do. I decided to reverse engineer my ring to see how many more features I could unlock.

A smart device has three main layers: hardware, firmware and software.

<img src="hardware/images/three-layers.png" alt="Three layers of a smart device" width="750">

This project explores the ring's chips and Bluetooth commands, then uses that knowledge to create a new app with:

- More efficient Bluetooth syncing and adjustable measurement frequency
- Battery history, discharge estimates and charging-time tracking
- 12-hour and 24-hour display settings
- Improved health, sleep and activity tracking, plus temperature monitoring experiments
- AI data analysis using locally hosted models

You do not need to replace the original firmware to use the app.

**Instructables:** [I Hacked My Smart Ring, So Can You](https://www.instructables.com/I-Hacked-My-Smart-Ring-So-Can-You/) — a three-chapter guide by [NewsonsElectronics](https://www.instructables.com/member/NewsonsElectronics/).

| Chapter | Supporting files |
| --- | --- |
| [1. Hardware](hardware/) | Teardown, component table and datasheets |
| [2. Firmware](firmware/) | Firmware research, protocol diagrams and [command reference](COMMANDS.md) |
| [3. Software](software/) | Latest APK, web app and screenshots |

## Chapter 1: the Hardware

### Teardown

Before I could change the software, I wanted to understand what was actually inside the ring.

<img src="hardware/R11C%20Smart%20Ring%20Main%20Components.png" alt="R11C main component table" width="800">

<img src="hardware/R11C%20Smart%20Ring%20Main%20Hardware.png" alt="Annotated R11C teardown" width="800">

The [hardware folder](hardware/) contains the component images, the public ST reference datasheet and Realtek's manufacturer-hosted datasheet link.

### 1. Microcontroller – Realtek RTL8762ESF

<img src="hardware/images/mcu-reference.png" alt="Realtek MCU reference photo" width="250">

This 32-bit ARM Cortex-M0+ MCU (up to 40 MHz) processes sensor readings, controls the display and timekeeping, and communicates with the phone. Interfaces include I²C, SPI, UART, GPIO and PWM.

- **Memory:** 104 KB SRAM, 272 KB ROM and 512 KB flash in the ESF variant.
- **Radio frequency:** integrated 2.4 GHz transceiver and Bluetooth LE 5.2.
- **Power:** Active TX is typically around 13.1 mA at the datasheet's stated operating point. Deep LPS and Deep Sleep also help conserve energy.

<img src="software/images/app-sync-slider.png" alt="APP Sync frequency slider" width="550">

One feature I added is an adjustable APP Sync slider. By requesting only missing history, the app reduces unnecessary radio activity.

Battery-saving command prefixes: `76 00` (read), `76 01 01` (enable) and `76 01 00` (disable). These are ring protocol commands, not hardware sleep-state registers; setting support depends on firmware.

### 2. Accelerometer – ST LIS2DOC

<img src="hardware/images/accelerometer-reference.png" alt="Related ST accelerometer reference" width="250">

The accelerometer measures motion along three axes and the readings are used for step counting, motion and sleep-pattern tracking. The related LIS2DTW12 datasheet describes acceleration ranges of ±2, ±4, ±8 and ±16 g, digital communication, low-power operation and a built-in temperature sensor.

### Temperature Sensing

<img src="hardware/images/temperature-reference.png" alt="ST reference for the temperature sensor" width="650">

The reference sensor provides temperature data that the MCU can read. I added temperature monitoring to explore how the ring could estimate skin temperature. The raw temperature register command is `C7 01 26 01`.

<img src="hardware/images/ring-worn.png" alt="R11C smart ring worn on a finger" width="460">

The raw register value is not a calibrated skin-temperature measurement.

## Chapter 2: the Firmware

Now that I understood the hardware, I wanted to find out how the phone communicates with the ring. By understanding the commands I could build a different app without replacing the original firmware.

### 1. Bluetooth Communication

<img src="firmware/images/ble-protocol.png" alt="BLE phone and ring communication" width="750">

The phone acts as the BLE central and the ring as the peripheral. The phone writes a command, the MCU processes it and returns a notification.

| Service | UUID |
| --- | --- |
| UART | `6e40fff0-b5a3-f393-e0a9-e50e24dcca9e` |
| UART write | `6e400002-b5a3-f393-e0a9-e50e24dcca9e` |
| UART notify | `6e400003-b5a3-f393-e0a9-e50e24dcca9e` |
| Bulk | `de5bf728-d711-4e47-af26-65e3012a5dc7` |
| Bulk write | `de5bf72a-d711-4e47-af26-65e3012a5dc7` |
| Bulk notify | `de5bf729-d711-4e47-af26-65e3012a5dc7` |

### 2. The Data Packet

<img src="firmware/images/packet-format.png" alt="R11C 16-byte UART packet" width="750">

Each UART command contains 16 bytes: command, parameters/zero padding, and the checksum (sum of the first 15 bytes modulo 256).

Example: Read the battery level.

```
03 00 00 00 00 00 00 00 00 00 00 00 00 00 00 03
```

Bulk packets use a different format for larger records such as sensor history: BC, action, payload length, CRC16/MODBUS and payload.

### 3. Testing the Commands

<img src="firmware/images/nrf-connect.png" alt="nRF Connect Bluetooth debugger" width="240"> <img src="firmware/images/manual-uart.png" alt="Manual UART command tester" width="440">

I used nRF Connect and developed my own HTML Bluetooth command tester. It lets me enter hexadecimal commands, calculate checksums and inspect the responses from the MCU.

1. Open the [Smart Ring Command Tester](https://newsonselectronics.github.io/Smart-Ring/tester.html) in a Web Bluetooth-compatible browser.
2. Enable Bluetooth, connect to your R11C and select UART.
3. Enter a read command such as `03`, send it and inspect the received response.

### 4. The R11C Command Reference

I compiled commands from testing and research into PulseLoop and QRing. The tester adds UART padding and checksums.

<img src="firmware/images/commands-1.png" alt="R11C command table 1" width="750">

<img src="firmware/images/commands-2.png" alt="R11C command table 2" width="750">

<img src="firmware/images/commands-3.png" alt="R11C command table 3" width="750">

See the [full command reference](COMMANDS.md) and [download the PDF table](firmware/R11C-command-reference.pdf). Start with read-only commands. Writes can alter settings or erase data.

### 5. Modifying Firmware

<img src="firmware/images/firmware-debugger.jpg" alt="Offline firmware debugger" width="600">

My next project is to obtain the exact R11C firmware and develop my own version, potentially unlocking button remapping, display modes and further control of sensors and power management.

I added a Firmware Update page and an offline debugger that inspects local BIN metadata, hex data, size and integrity checks. The bulk protocol carries firmware metadata, numbered data blocks and status responses. I have not obtained an authorised update for the exact R11C.

The [firmware research folder](firmware/) contains the two related RT11CR files. **Offline analysis only — do not flash these onto the R11C.**

## Chapter 3: the Software – Creating the App

<img src="software/images/Smart%20Ring%20Home%20V9.png" alt="Smart Ring dashboard with example readings" width="310">

Now that I understood the hardware and firmware, I could develop my own app to improve the interface, keep personal readings on my phone and explore features not exposed by the manufacturer's app.

### 1. Efficient Syncing and Power Management

#### Sync Only the History You Need

<img src="software/images/app-sync-slider.png" alt="APP Sync frequency" width="550">

<img src="software/images/incremental-sync.png" alt="Incremental history sync" width="650">

After analysing QRing and other app code I noticed repeated history requests can retrieve data already on the phone. Since active Bluetooth transmission requires current, my app checks stored readings and requests only missing history where the protocol supports it.

#### Battery Management

<img src="software/images/battery-management.png" alt="Battery management" width="285"> <img src="software/images/battery-history.png" alt="Charging and battery history" width="285">

The app records the battery level each time it syncs. This allows me to compare estimated charging duration, discharge rate, remaining battery life and different sync settings.

### 2. 12-Hour and 24-Hour Display

<img src="software/images/display-settings.jpg" alt="12/24-hour display setting" width="285">

The app exposes the ring's time-format setting.

- Read: `0A 01`
- 12-hour: `0A 02 01`
- 24-hour: `0A 02 00`

Preserve the remaining profile bytes when writing.

### 3. Vitals and Personal Baselines

<img src="software/images/vitals.png" alt="Vitals and personal baseline" width="220"> <img src="software/images/activity.png" alt="Activity" width="220"> <img src="software/images/sleep.png" alt="Sleep" width="220">

The app displays heart rate, HRV, blood oxygen, stress and temperature history alongside steps, workouts and sleep. Personal baselines help compare readings to my own usual range. App previews use example readings.

### 4. AI Data Analysis

<img src="software/images/example-vitals-graph.png" alt="Colour-coded example vitals graph" width="400">

AI can interpret graphs and readings and help identify trends across heart rate, HRV, activity and sleep. I wanted this analysis to run locally on my computer without uploading personal health data to a cloud service.

<img src="software/images/ollama-logo.png" alt="Ollama" width="310">

#### Setting Up Local AI

1. Install [Ollama](https://ollama.com/download) and download a local model such as Qwen2.5 1.5B Instruct.
2. In Ollama settings, enable **Expose Ollama to the network** on your trusted home Wi-Fi.

<img src="software/images/ollama-network.png" alt="Ollama network settings" width="650">

3. In Smart Ring settings, open AI Coach, enter your computer's local IP address and port 11434 (for example, `http://192.168.1.100:11434`), detect the server and select your local model.

<img src="software/images/settings.png" alt="Smart Ring settings" width="240"> <img src="software/images/ai-analysis.png" alt="Example AI analysis" width="240">

My original PulseLoop setup sometimes took one to two minutes to return an answer. I reduced the amount of data sent, kept the model ready and added streaming, so the response appears line by line as it is generated.

## Try It Yourself

<img src="software/images/smart-ring-icon.png" alt="Smart Ring app icon" width="144">

Feel free to download the Smart Ring app, try it with your own R11C and build on what I have discovered.

- **[Download Smart Ring V10 APK (Android)](https://github.com/NewsonsElectronics/Smart-Ring/raw/refs/heads/main/software/Smart-Ring-R11-V10.apk)** — latest signed test build; earlier builds are in [android/](android/).
- [Open the web app](https://newsonselectronics.github.io/Smart-Ring/) · [Open the command tester](https://newsonselectronics.github.io/Smart-Ring/tester.html).
- [Project files](software/) · [Firmware research](firmware/) · [Hardware references](hardware/).

V10 retains V9's clock format and sync features and adds streamed local Ollama responses, conversation history and usage/timing statistics. Mocked tests passed; physical APK testing is ongoing. This is an electronics research project, not medical software.

## Credits

Protocol references include [PulseLoopAndroid](https://github.com/foureight84/PulseLoopAndroid/tree/v2.13.0%2B97), [PulseLoopiOS](https://github.com/saksham2001/PulseLoopiOS), and [colmi_r02_client](https://github.com/tahnok/colmi_r02_client). See [third-party notices](THIRD_PARTY_NOTICES.md). The project's own publication license has not been chosen yet. Upstream attribution is retained.
