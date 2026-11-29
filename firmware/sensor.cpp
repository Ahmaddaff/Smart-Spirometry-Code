#include "sensor.h"
#include <Wire.h>

bool PressureSensor::begin(uint8_t address) {
  addr_ = address;
  Wire.begin(PIN_I2C_SDA, PIN_I2C_SCL);
  Wire.setClock(400000);
  Wire.beginTransmission(addr_);
  ready_ = (Wire.endTransmission() == 0);
  return ready_;
}

float PressureSensor::readPressurePa() {
  if (!ready_) return NAN;
  Wire.beginTransmission(addr_);
  Wire.write(0x00);                 // start measurement
  if (Wire.endTransmission() != 0) return NAN;
  delayMicroseconds(500);           // conversion time
  Wire.requestFrom(addr_, (uint8_t)2);
  if (Wire.available() < 2) return NAN;
  int16_t raw = (Wire.read() << 8) | Wire.read();
  // Placeholder scale: 1 count = 0.125 Pa for a +/-500 Pa sensor
  return raw * 0.125f;
}
