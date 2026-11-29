#include "flow.h"

// Integration is header-inline for speed; this translation unit documents
// the numerical contract and provides a sanity helper for telemetry.
bool flowIsPlausible(float flowLps) {
  // Physically plausible human respiratory flow is within +/- 20 L/s.
  return isnan(flowLps) == false && fabsf(flowLps) <= 20.0f;
}
