# Smart Ring (R11) V18

Android Chrome Web Bluetooth app for the R11C-compatible ring. Open the published HTTPS URL, connect your ring, and use the Install App option in Settings (or Chrome's menu). On reopening, the app attempts to reconnect to a previously authorized device and sync recorded history. Manual connection remains available. If firmware information is unavailable after an update, disconnect and reconnect to grant the device-information service permission.

V18 adds battery and firmware reads, battery history, discharge estimates and inferred charging sessions, source-backed monitoring controls, spot measurements, local profile, nutrition log, activity recording, goal sliders and long-press card reordering. Battery and health history remain in the browser, and export is JSON. Charging duration is estimated between sampled battery increases, not measured charger-on time. The day/night scheduler requires an open connected app; Web Bluetooth cannot guarantee background operation. Monitoring writes are only initiated by the user or an explicitly enabled foreground scheduler. Hardware testing on an actual R11C remains necessary.

UI and protocol reference: [PulseLoopAndroid](https://github.com/foureight84/PulseLoopAndroid), v2.13.0+97, CC BY 4.0. Ring artwork from upstream. Roboto fonts under OFL. Newson's Electronics adaptation.

V18 verifies display writes by reading the ring again before indicating success. It adds adjustable foreground sync frequency, a daily real-temperature fallback when enabled and no current-day reading is present, and an explicit Device Information read. No background-sync guarantee in a PWA.
