# Hardware Guide

## Bill of materials

| Part | Qty | Notes |
| --- | --- | --- |
| ESP32 DevKit v1 | 1 | WiFi + BLE, 3.3 V logic |
| SDP3x / BMP390 differential pressure sensor | 1 | I2C, +/- 500 Pa range |
| Disposable mouthpiece + orifice adapter | 1 | 2.5 mm calibrated orifice |
| MicroSD card module | 1 | SPI, 3.3 V level-shifted |
| 3.7 V LiPo + TP4056 charger | 1 | Portable operation |
| OLED SSD1306 128x64 | 1 | Optional live flow display |
| Push button + LED | 1 | Start maneuver / status |

## Wiring (I2C + SPI)

| Signal | ESP32 Pin |
| --- | --- |
| Sensor SDA | GPIO 21 |
| Sensor SCL | GPIO 22 |
| SD CS | GPIO 5 |
| SD MOSI | GPIO 23 |
| SD SCK | GPIO 18 |
| SD MISO | GPIO 19 |
| Start button | GPIO 4 (INPUT_PULLUP) |
| Status LED | GPIO 2 |

## Safety

- Use a **new disposable mouthpiece** per subject.
- Never share mouthpieces without sterilization.
- Keep pressure within the sensor's rated range; add a relief vent.
