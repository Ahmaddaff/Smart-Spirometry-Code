# Pinout Reference

Quick reference for `firmware/config.h`. All pins are ESP32 GPIO numbers.

| Constant | GPIO | Direction | Function |
| --- | --- | --- | --- |
| `PIN_I2C_SDA` | 21 | I/O | Pressure sensor data |
| `PIN_I2C_SCL` | 22 | Output | Pressure sensor clock |
| `PIN_SD_CS` | 5 | Output | microSD chip select |
| `PIN_SD_MOSI` | 23 | Output | SPI master out |
| `PIN_SD_MISO` | 19 | Input | SPI master in |
| `PIN_SD_SCK` | 18 | Output | SPI clock |
| `PIN_START_BTN` | 4 | Input | Start / stop maneuver |
| `PIN_STATUS_LED` | 2 | Output | Status indicator |
| `PIN_OLED_SDA` | 21 | I/O | Shared I2C bus |
| `PIN_OLED_SCL` | 22 | Output | Shared I2C bus |

I2C devices share bus 21/22; ensure unique addresses (SDP3x `0x63`,
SSD1306 `0x3C`).
