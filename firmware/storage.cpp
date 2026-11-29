#include "storage.h"
#include "config.h"

bool ManeuverStorage::begin() {
  return SD.begin(PIN_SD_CS);
}

bool ManeuverStorage::startManeuver(unsigned long id) {
  filename_ = "/spiro_" + String(id) + ".csv";
  file_ = SD.open(filename_, FILE_WRITE);
  if (!file_) return false;
  file_.println("t_ms,flow_lps,volume_l");
  return true;
}

bool ManeuverStorage::appendSample(unsigned long tMs, float flowLps, float volumeL) {
  if (!file_) return false;
  file_.printf("%lu,%.4f,%.4f\n", tMs, flowLps, volumeL);
  return true;
}

void ManeuverStorage::endManeuver() {
  if (file_) { file_.flush(); file_.close(); }
}
