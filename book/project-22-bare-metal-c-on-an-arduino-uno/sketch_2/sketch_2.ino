void setup() {
  DDRB |= (1 << DDB5);        // pin 13 (PB5) as an output
}

void loop() {
  PORTB ^= (1 << PORTB5);     // toggle pin 13
  delay(500);
}
