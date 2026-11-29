#pragma once
#include <Arduino.h>
#include <SD.h>

/** Appends a single CSV sample row for a maneuver. */
class ManeuverStorage {
 public:
  bool begin();
  bool startManeuver(unsigned long id);
  bool appendSample(unsigned long tMs, float flowLps, float volumeL);
  void endManeuver();
  String currentFilename() const { return filename_; }
 private:
  String filename_;
  File file_;
};
