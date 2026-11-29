#pragma once
#include <Arduino.h>

/** Minimal serial telemetry formatter for debugging maneuvers. */
class Telemetry {
 public:
  static void printHeader();
  static void printSample(unsigned long tMs, float flowLps, float volumeL);
  static void printEvent(const char* label);
};
