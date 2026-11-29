#pragma once
#include <Arduino.h>

/** Thin I2C wrapper for a differential pressure sensor. */
class PressureSensor {
 public:
  bool begin(uint8_t address = 0x63);
  /** Returns differential pressure in Pascals, or NAN on error. */
  float readPressurePa();
  bool isReady() const { return ready_; }
 private:
  uint8_t addr_ = 0x63;
  bool ready_ = false;
};
