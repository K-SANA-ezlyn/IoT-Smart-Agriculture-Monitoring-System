#include <DHT.h>

// =====================================================
// DHT22
// =====================================================

#define DHTPIN 4
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);

// =====================================================
// Sensor Pins
// =====================================================

#define SOIL_SENSOR_PIN 34
#define WATER_SENSOR_PIN 35

// =====================================================
// Thresholds
// =====================================================

#define SOIL_THRESHOLD 30
#define TEMP_THRESHOLD 35
#define WATER_THRESHOLD 20

// =====================================================
// Setup
// =====================================================

void setup() {

  Serial.begin(115200);

  dht.begin();

  delay(2000);

  Serial.println();
  Serial.println("====================================");
  Serial.println(" SMART AGRICULTURE SYSTEM STARTED ");
  Serial.println("====================================");
}

// =====================================================
// Main Loop
// =====================================================

void loop() {

  // ---------------------------------
  // Read DHT22
  // ---------------------------------

  float temperature =
      dht.readTemperature();

  float humidity =
      dht.readHumidity();

  // ---------------------------------
  // Read Soil Moisture
  // ---------------------------------

  int soilRaw =
      analogRead(SOIL_SENSOR_PIN);

  int soilPercent =
      map(
          soilRaw,
          0,
          4095,
          100,
          0
      );

  soilPercent =
      constrain(
          soilPercent,
          0,
          100
      );

  // ---------------------------------
  // Read Water Level
  // ---------------------------------

  int waterRaw =
      analogRead(WATER_SENSOR_PIN);

  int waterPercent =
      map(
          waterRaw,
          0,
          4095,
          100,
          0
      );

  waterPercent =
      constrain(
          waterPercent,
          0,
          100
      );

  // ---------------------------------
  // Dashboard Output
  // ---------------------------------

  Serial.println();
  Serial.println(
      "===================================="
  );

  Serial.println(
      " SMART FARM STATUS REPORT "
  );

  Serial.println(
      "===================================="
  );

  Serial.print("Temperature : ");
  Serial.print(temperature);
  Serial.println(" °C");

  Serial.print("Humidity    : ");
  Serial.print(humidity);
  Serial.println(" %");

  Serial.print("Soil Moisture : ");
  Serial.print(soilPercent);
  Serial.println(" %");

  Serial.print("Water Level   : ");
  Serial.print(waterPercent);
  Serial.println(" %");

  Serial.println();

  // ---------------------------------
  // Soil Check
  // ---------------------------------

  if (soilPercent < SOIL_THRESHOLD) {

    Serial.println(
      "🚨 ALERT : DRY SOIL DETECTED"
    );

    Serial.println(
      "🚿 PUMP STATUS : ON"
    );
  }
  else {

    Serial.println(
      "✅ SOIL CONDITION : HEALTHY"
    );

    Serial.println(
      "🚿 PUMP STATUS : OFF"
    );
  }

  // ---------------------------------
  // Temperature Check
  // ---------------------------------

  if (temperature > TEMP_THRESHOLD) {

    Serial.println(
      "🌡 ALERT : HIGH TEMPERATURE"
    );
  }

  // ---------------------------------
  // Water Tank Check
  // ---------------------------------

  if (waterPercent < WATER_THRESHOLD) {

    Serial.println(
      "💧 ALERT : LOW WATER LEVEL"
    );
  }

  Serial.println(
      "===================================="
  );

  delay(3000);
}