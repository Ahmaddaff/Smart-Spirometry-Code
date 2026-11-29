#pragma once
#include <Arduino.h>

/** Non-blocking LED state indicator. */
class StatusLed {
 public:
  void begin(uint8_t pin);
  void solid(bool on);
  void blink(unsigned long intervalMs);
  void update();
 private:
  uint8_t pin_ = 2;
  bool blink_ = false;
  unsigned long interval_ = 500;
  unsigned long last_ = 0;
  bool state_ = false;
};
