#include "led.h"

void StatusLed::begin(uint8_t pin) { pin_ = pin; pinMode(pin_, OUTPUT); }
void StatusLed::solid(bool on) { blink_ = false; state_ = on; digitalWrite(pin_, on); }
void StatusLed::blink(unsigned long intervalMs) { blink_ = true; interval_ = intervalMs; }
void StatusLed::update() {
  if (!blink_) return;
  unsigned long now = millis();
  if (now - last_ >= interval_) {
    last_ = now;
    state_ = !state_;
    digitalWrite(pin_, state_);
  }
}
