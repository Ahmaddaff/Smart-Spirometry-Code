#include "network.h"
#include <WiFi.h>
#include <HTTPClient.h>
#include "config.h"

bool NetworkTransport::connectWiFi() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASS);
  for (int i = 0; i < 40 && WiFi.status() != WL_CONNECTED; ++i) delay(250);
  return WiFi.status() == WL_CONNECTED;
}

bool NetworkTransport::begin() { return connectWiFi(); }
bool NetworkTransport::connected() { return WiFi.status() == WL_CONNECTED; }

bool NetworkTransport::postManeuver(const String& filename) {
  if (!connected() && !connectWiFi()) return false;
  HTTPClient http;
  http.begin(String(INGEST_HOST) + INGEST_ENDPOINT);
  http.addHeader("Content-Type", "application/json");
  String body = "{\"deviceId\":\"" + String(DEVICE_ID)
              + "\",\"file\":\"" + filename + "\"}";
  int code = http.POST(body);
  http.end();
  return code >= 200 && code < 300;
}
