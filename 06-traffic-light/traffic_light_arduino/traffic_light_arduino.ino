// Project 6: A pedestrian crossing (a state machine without blocking delays)
// Board: Arduino Uno
// Wiring (each LED: long leg -> 220 ohm resistor -> pin, short leg -> GND):
//   red -> pin 5, amber -> pin 6, green -> pin 7, button -> pin 2 and GND.

enum State { GREEN, AMBER, RED, RED_WALK, RED_AMBER };

const int RED_PIN = 5, AMBER_PIN = 6, GREEN_PIN = 7, BUTTON_PIN = 2;
State state = GREEN;
unsigned long entered = 0;
bool request = false;

void show(State s) {
  digitalWrite(RED_PIN,   s == RED || s == RED_WALK || s == RED_AMBER);
  digitalWrite(AMBER_PIN, s == AMBER || s == RED_AMBER);
  digitalWrite(GREEN_PIN, s == GREEN);
  const char* names[] = {"GREEN", "AMBER", "RED", "RED_WALK", "RED_AMBER"};
  Serial.print("state: ");
  Serial.println(names[s]);
}

void enter(State s) {
  state = s;
  entered = millis();
  show(s);
}

void setup() {
  pinMode(RED_PIN, OUTPUT);
  pinMode(AMBER_PIN, OUTPUT);
  pinMode(GREEN_PIN, OUTPUT);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  Serial.begin(115200);
  enter(GREEN);
}

void loop() {
  unsigned long elapsed = millis() - entered;

  if (state == GREEN && digitalRead(BUTTON_PIN) == LOW && !request) {
    request = true;
    Serial.println("button pressed: crossing requested");
  }

  switch (state) {
    case GREEN:     if (request) { request = false; enter(AMBER); } break;
    case AMBER:     if (elapsed >= 3000) enter(RED);        break;
    case RED:       if (elapsed >= 1000) enter(RED_WALK);   break;
    case RED_WALK:  if (elapsed >= 8000) enter(RED_AMBER);  break;
    case RED_AMBER: if (elapsed >= 2000) enter(GREEN);      break;
  }
}
