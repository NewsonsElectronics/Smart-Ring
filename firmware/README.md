# Firmware research references

These two files are provided for offline reverse-engineering experiments. **Do not flash them to an R11C.** The original RT11CR image is for hardware RT11CR_V1.0, not the RT11C_V1.0 hardware in my ring. The counter experiment is an unverified static patch, not a validated firmware update. It includes its original offline README and tests.

- `RT11CR_1.00.08_250514 (1).bin` — reference binary supplied for research; SHA-256 `3223c2a33c9b313e53c03902ff72d9e80c21107076d5502ac09386392cf8fe28`.
- `RT11CR Counter Experiment - OFFLINE ONLY.zip` — offline counter proof of concept; SHA-256 `0f43aee6e58d817c2de8f8e98cef3856ff79d01ddd49f77b4e536d423d1a24bc`.

The [command tester](https://newsonselectronics.github.io/Smart-Ring/tester.html) can examine the files locally and interpret previously captured OTA packets without sending firmware to the ring. Exact matching stock recovery firmware and hardware-specific validation are still needed for any flashing experiment.


## Protocol diagrams and command tables

- [Bluetooth LE communication](images/ble-protocol.png)
- [UART packet format](images/packet-format.png)
- [Manual UART test](images/manual-uart.png)
- [Command reference tables (PDF)](R11C-command-reference.pdf) · [full command list](../COMMANDS.md)
- [Offline firmware debugger](images/firmware-debugger.jpg)
