#pragma once
#include <Arduino.h>

/** Trapezoidal integrator turning flow (L/s) into volume (L). */
class VolumeIntegrator {
 public:
  void reset() { volume_ = 0.0f; prevFlow_ = 0.0f; }
  /** dtSec is the fixed sample interval in seconds. */
  float update(float flowLps, float dtSec) {
    volume_ += 0.5f * (prevFlow_ + flowLps) * dtSec;
    prevFlow_ = flowLps;
    return volume_;
  }
  float volume() const { return volume_; }
 private:
  float volume_ = 0.0f;
  float prevFlow_ = 0.0f;
};
