# Firmware Build & Flash

## Option A — Arduino IDE

- Boards Manager -> install **esp32 by Espressif Systems**
- Sketch -> Include Library -> install nothing extra (uses bundled `Wire`, `SD`, `WiFi`, `HTTPClient`)
- Select board **ESP32 Dev Module**, port `/dev/ttyUSB0` (or COMx)
- Upload

## Option B — PlatformIO (`platformio.ini`)

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
```

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| `SD.begin()` fails | Wrong CS pin / no card | Check GPIO 5, format FAT32 |
| Sensor NAN | Bad I2C address | Scan with I2C scanner, update `begin(addr)` |
| Upload fails | Bootloader timing | Hold BOOT while uploading |
