// Project 5: Control a servo motor with a knob
// Board: Arduino Uno
// Wiring (SG90 micro servo):
//   brown/black -> GND, red -> 5V, orange/yellow -> pin 10.
//   Potentiometer: outer legs to 5V and GND, middle leg to A0.

#include <Servo.h>

Servo servo;
const int KNOB_PIN = A0;
int last = -100;   // forces the first reading to move the servo

void setup() {
  servo.attach(10);
  Serial.begin(115200);
}

void loop() {
  int angle = map(analogRead(KNOB_PIN), 0, 1023, 0, 180);
  if (abs(angle - last) >= 2) {     // ignore tiny changes, so the servo does not jitter
    servo.write(angle);
    Serial.print("angle: ");
    Serial.println(angle);
    last = angle;
  }
  delay(20);
}
