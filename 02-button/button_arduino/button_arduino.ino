// Project 2: A button that toggles an LED (with debouncing)
// Board: Arduino Uno
// Wiring:
//   Button: one leg to pin 2, the other leg to GND.
//   LED: long leg -> 220 ohm resistor -> pin 8, short leg -> GND.

const int BUTTON_PIN = 2;
const int LED_PIN = 8;
const unsigned long DEBOUNCE_MS = 30;

int lastState = HIGH;
unsigned long lastChange = 0;
bool ledOn = false;

void setup() {
  pinMode(BUTTON_PIN, INPUT_PULLUP);  // reads HIGH when released, LOW when pressed
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(115200);
  Serial.println("Press the button to toggle the LED.");
}

void loop() {
  int state = digitalRead(BUTTON_PIN);
  unsigned long now = millis();

  if (state != lastState && now - lastChange > DEBOUNCE_MS) {
    lastChange = now;
    lastState = state;
    if (state == LOW) {               // LOW means pressed, because of the pull-up
      ledOn = !ledOn;
      digitalWrite(LED_PIN, ledOn ? HIGH : LOW);
      Serial.print("Pressed -> LED ");
      Serial.println(ledOn ? "on" : "off");
    }
  }
}
