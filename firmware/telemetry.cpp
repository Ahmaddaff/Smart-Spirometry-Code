#include "telemetry.h"

void Telemetry::printHeader() { Serial.println("t_ms,flow_lps,volume_l"); }
void Telemetry::printSample(unsigned long tMs, float flowLps, float volumeL) {
  Serial.printf("%lu,%.4f,%.4f\n", tMs, flowLps, volumeL);
}
void Telemetry::printEvent(const char* label) {
  Serial.printf("# EVENT %s at %lu ms\n", label, millis());
}
