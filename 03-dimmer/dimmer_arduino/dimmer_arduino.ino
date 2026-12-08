// Project 3: A dimmer (analog input -> PWM output)
// Board: Arduino Uno
// Wiring:
//   Potentiometer: outer legs to 5V and GND, middle leg to A0.
//   LED: long leg -> 220 ohm resistor -> pin 9 (a PWM pin, marked with ~), short leg -> GND.

const int KNOB_PIN = A0;
const int LED_PIN = 9;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  int raw = analogRead(KNOB_PIN);           // 0 ... 1023
  int brightness = map(raw, 0, 1023, 0, 255);
  analogWrite(LED_PIN, brightness);         // PWM duty cycle 0 ... 255

  float volts = raw * 5.0 / 1023.0;
  Serial.print("knob: ");
  Serial.print(raw);
  Serial.print("   ");
  Serial.print(volts, 2);
  Serial.print(" V   brightness ");
  Serial.print(brightness * 100 / 255);
  Serial.println("%");
  delay(100);
}
