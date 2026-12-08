// Project 1: Blink
// Board: Arduino Uno (or any Arduino-compatible board)
// Wiring: none. We use the LED that is already on the board (pin 13).

void setup() {
  pinMode(LED_BUILTIN, OUTPUT);   // tell the chip this pin drives something
  Serial.begin(115200);           // open the serial monitor at 115200 baud
}

unsigned long count = 0;

void loop() {
  digitalWrite(LED_BUILTIN, HIGH);  // HIGH = 5 volts = LED on
  Serial.print("LED on  ");
  Serial.println(count);
  delay(500);                       // wait half a second

  digitalWrite(LED_BUILTIN, LOW);   // LOW = 0 volts = LED off
  Serial.print("LED off ");
  Serial.println(count);
  delay(500);

  count++;
}
