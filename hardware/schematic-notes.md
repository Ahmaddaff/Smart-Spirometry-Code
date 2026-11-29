# Schematic Notes

This document records the connection intent; a KiCad schematic can be added later.

## Power

- LiPo -> TP4056 -> 3.3 V LDO -> ESP32 VIN + sensor + SD + OLED.
- Common ground across all modules.
- Add 100 uF decoupling capacitor near the ESP32 VIN.

## I2C bus

- SDA = GPIO 21, SCL = GPIO 22, 4.7 kOhm pull-ups to 3.3 V.
- SDP3x address 0x63, SSD1306 address 0x3C (no conflict).

## SPI bus

- Shared MOSI/MISO/SCK; SD CS on GPIO 5.
- Level-shift MOSI/SCK/CS if the SD module is 5 V-only.

## Inputs

- Start button between GPIO 4 and GND (internal pull-up enabled).
- Status LED with 220 ohm resistor on GPIO 2.
