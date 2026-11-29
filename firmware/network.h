#pragma once
#include <Arduino.h>

/** WiFi + HTTP transport with retry for maneuver uploads. */
class NetworkTransport {
 public:
  bool begin();
  bool connected();
  bool postManeuver(const String& filename);
 private:
  bool connectWiFi();
};
