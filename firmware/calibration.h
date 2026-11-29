#pragma once
#include "config.h"

/**
 * Convert raw differential pressure (Pa) to volumetric flow (L/s).
 * Q = C * sqrt(2 * |dP| / rho), sign preserved.
 */
inline float pressureToFlowLps(float pressurePa) {
  float dp = pressurePa - P_ZERO_PA;
  float sign = (dp < 0.0f) ? -1.0f : 1.0f;
  float mag = ORIFICE_C * sqrtf((2.0f * fabsf(dp)) / AIR_DENSITY_KG_M3);
  return sign * mag * PA_TO_LPS_SCALE;
}

/** Rolling zero-offset estimator for drift compensation. */
class ZeroTracker {
 public:
  void reset() { sum_ = 0.0f; count_ = 0; offset_ = P_ZERO_PA; }
  void push(float rawPa) {
    sum_ += rawPa;
    if (++count_ >= 200) { offset_ = sum_ / count_; sum_ = 0.0f; count_ = 0; }
  }
  float offset() const { return offset_; }
 private:
  float sum_ = 0.0f;
  int count_ = 0;
  float offset_ = P_ZERO_PA;
};
