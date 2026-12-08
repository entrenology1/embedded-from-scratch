// Project 4: Read a temperature sensor and log it
// Board: Arduino Uno
// Wiring (TMP36 analog temperature sensor, flat side facing you):
//   left leg -> 5V, middle leg -> A1, right leg -> GND.

const int SENSOR_PIN = A1;
const int SAMPLES = 16;   // averaging several readings removes most of the noise

float lowest = 1000.0, highest = -1000.0;

float readCelsius() {
  long total = 0;
  for (int i = 0; i < SAMPLES; i++) {
    total += analogRead(SENSOR_PIN);
    delay(2);
  }
  float volts = (total / (float)SAMPLES) * 5.0 / 1023.0;
  return (volts - 0.5) * 100.0;   // TMP36: 0.5 V at 0 C, 10 mV per degree
}

void setup() {
  Serial.begin(115200);
}

void loop() {
  float c = readCelsius();
  float f = c * 9.0 / 5.0 + 32.0;
  lowest = min(lowest, c);
  highest = max(highest, c);

  Serial.print(millis() / 1000);
  Serial.print("s  ");
  Serial.print(c, 1);
  Serial.print(" C  ");
  Serial.print(f, 1);
  Serial.print(" F   (min ");
  Serial.print(lowest, 1);
  Serial.print("  max ");
  Serial.print(highest, 1);
  Serial.println(")");
  delay(2000);
}
