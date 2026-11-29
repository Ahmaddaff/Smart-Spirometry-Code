#pragma once

// ---- Sampling ----
#define SAMPLE_RATE_HZ      100
#define DT_MS               (1000 / SAMPLE_RATE_HZ)
#define MANEUVER_MAX_MS     15000
#define MANEUVER_MIN_MS     1000

// ---- Pins ----
#define PIN_I2C_SDA         21
#define PIN_I2C_SCL         22
#define PIN_SD_CS           5
#define PIN_SD_MOSI         23
#define PIN_SD_MISO         19
#define PIN_SD_SCK          18
#define PIN_START_BTN       4
#define PIN_STATUS_LED      2

// ---- Calibration ----
#define P_ZERO_PA           0.0f       // Update after zero calibration
#define ORIFICE_C           0.62f      // Discharge coefficient
#define AIR_DENSITY_KG_M3   1.225f
#define PA_TO_LPS_SCALE     1000.0f

// ---- Network ----
#define WIFI_SSID           "YOUR_WIFI"
#define WIFI_PASS           "YOUR_PASSWORD"
#define INGEST_HOST         "http://192.168.1.50:3000"
#define INGEST_ENDPOINT     "/api/readings"
#define DEVICE_ID           "SPIRO-ESP32-01"
