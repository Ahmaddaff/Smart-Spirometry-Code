#include "config.h"
#include "sensor.h"
#include "calibration.h"
#include "flow.h"
#include "storage.h"
#include "network.h"

PressureSensor sensor;
ManeuverStorage storage;
NetworkTransport net;
VolumeIntegrator integrator;

bool recording = false;
unsigned long startMs = 0;
unsigned long maneuverId = 0;
float zeroPa = P_ZERO_PA;

void setup() {
  Serial.begin(115200);
  pinMode(PIN_START_BTN, INPUT_PULLUP);
  pinMode(PIN_STATUS_LED, OUTPUT);
  sensor.begin();
  storage.begin();
  net.begin();
  Serial.println("Smart Spirometry ready");
}

void loop() {
  static bool prevBtn = HIGH;
  bool btn = digitalRead(PIN_START_BTN);
  if (btn == LOW && prevBtn == HIGH) {
    if (!recording) {
      recording = true;
      startMs = millis();
      maneuverId++;
      integrator.reset();
      storage.startManeuver(maneuverId);
      digitalWrite(PIN_STATUS_LED, HIGH);
    } else {
      recording = false;
      storage.endManeuver();
      net.postManeuver(storage.currentFilename());
      digitalWrite(PIN_STATUS_LED, LOW);
    }
    delay(50); // debounce
  }
  prevBtn = btn;

  if (recording && millis() - startMs <= MANEUVER_MAX_MS) {
    float pa = sensor.readPressurePa();
    float flowLps = pressureToFlowLps(pa - zeroPa);
    float volL = integrator.update(flowLps, DT_MS / 1000.0f);
    unsigned long t = millis() - startMs;
    storage.appendSample(t, flowLps, volL);
    Serial.printf("%lu,%.4f,%.4f\n", t, flowLps, volL);
    delay(DT_MS);
  }
}
