// Project 7: Find every I2C device on the bus
// Board: Arduino Uno
// Wiring: VCC -> 5V (or 3.3V, check your module), GND -> GND, SDA -> A4, SCL -> A5

#include <Wire.h>

void setup() {
  Wire.begin();
  Serial.begin(115200);
  while (!Serial) {}
  Serial.println("Scanning the I2C bus...");

  int count = 0;
  for (byte address = 0x08; address < 0x78; address++) {
    Wire.beginTransmission(address);
    if (Wire.endTransmission() == 0) {
      Serial.print("  found a device at 0x");
      if (address < 16) Serial.print("0");
      Serial.println(address, HEX);
      count++;
    }
  }

  if (count == 0) {
    Serial.println("No devices found. Check power, GND, SDA on A4 and SCL on A5.");
  } else {
    Serial.print(count);
    Serial.println(" device(s) found.");
  }
}

void loop() {}
