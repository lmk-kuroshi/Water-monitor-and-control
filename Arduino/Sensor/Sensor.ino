#include <OneWire.h>
#include "MKL_DS18B20.h"
#include "DFRobot_PH.h"

// Sensor pins
#define DS18B20_PIN A2
#define PH_PIN      A1
#define TURB_PIN    A3

OneWire oneWire(DS18B20_PIN);
MKL_DS18B20 tempSensor(&oneWire);
DFRobot_PH ph;

void setup() {
  Serial.begin(115200);
  tempSensor.begin();
  ph.begin();
  Serial.println("Sensor board ready. Send 'MEASURE'.");
}

void loop() {
  if (!Serial.available()) return;
  String cmd = Serial.readStringUntil('\n');
  cmd.trim();
  if (cmd.equalsIgnoreCase("MEASURE")) {
    // Nhiệt độ
    tempSensor.requestTemperatures();
    float temperature = tempSensor.getTempC();
    // pH
    float voltage = analogRead(PH_PIN) * (5.0 / 1023.0) * 1000; // mV
    float phValue = ph.readPH(voltage, temperature);
    // Turbidity
    float vT = analogRead(TURB_PIN) * (5.0 / 1023.0);
    float turbidity = 0;
    if (vT < 4.2) turbidity = -1120.4 * vT * vT + 5742.3 * vT - 4352.9;
    if (vT < 2.5) turbidity = 3000;  // saturate
    // Gửi kết quả
    Serial.print("Temperature: ");
    Serial.print(temperature,1);
    Serial.print(" C    pH: ");
    Serial.print(phValue,2);
    Serial.print("    Turbidity: ");
    Serial.print(turbidity,2);
    Serial.println(" NTU");
  }
}
