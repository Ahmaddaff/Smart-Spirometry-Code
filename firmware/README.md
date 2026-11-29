# ESP32 Firmware

Arduino-compatible firmware for the Smart Spirometry sensor node.

## Files

| File | Role |
| --- | --- |
| `spirometry_esp32.ino` | Main loop, button state machine, sampling |
| `config.h` | Pins, calibration constants, WiFi settings |
| `calibration.h` | Pressure -> flow conversion + zero tracker |
| `sensor.h/.cpp` | I2C differential pressure driver |
| `flow.h/.cpp` | Trapezoidal volume integration |
| `storage.h/.cpp` | microSD CSV logging |
| `network.h/.cpp` | WiFi + HTTP upload with retry |

## Flashing

1. Install the ESP32 board package in Arduino IDE.
2. Edit `config.h` (`WIFI_SSID`, `WIFI_PASS`, `INGEST_HOST`, calibration).
3. Select **ESP32 Dev Module**, upload at 115200 baud.
4. Open Serial Monitor at 115200 to see live `t_ms,flow_lps,volume_l` rows.

## Button behavior

- **Press once** — start recording a maneuver (LED on)
- **Press again** — stop, close CSV, upload over WiFi (LED off)
- **Auto-stop** — after `MANEUVER_MAX_MS` (15 s)
