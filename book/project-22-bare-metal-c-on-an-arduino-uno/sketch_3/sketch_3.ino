#include <avr/io.h>
#include <avr/interrupt.h>

volatile bool fast = false;              // shared with an interrupt, so volatile

ISR(TIMER1_COMPA_vect) {                 // runs every time Timer1 reaches OCR1A
  PINB = (1 << PINB5);                   // writing 1 to PINB toggles pin 13
}

ISR(INT0_vect) {                         // runs when the button on pin 2 is pressed
  static unsigned long last = 0;
  unsigned long now = millis();
  if (now - last > 200) {                // ignore bounce
    fast = !fast;
    OCR1A = fast ? 3124 : 15624;         // 0.2 s or 1 s between toggles
    TCNT1 = 0;
  }
  last = now;
}

void setup() {
  DDRB |= (1 << DDB5);                   // pin 13 output
  DDRD &= ~(1 << DDD2);                  // pin 2 input
  PORTD |= (1 << PORTD2);                // with its pull-up on

  cli();                                 // no interrupts while we configure
  TCCR1A = 0;
  TCCR1B = (1 << WGM12) | (1 << CS12) | (1 << CS10);  // CTC mode, prescaler 1024
  OCR1A = 15624;                         // 16 MHz / 1024 / 15625 = 1 Hz
  TIMSK1 = (1 << OCIE1A);                // enable the compare interrupt

  EICRA = (1 << ISC01);                  // INT0 on a falling edge (button press)
  EIMSK = (1 << INT0);                   // enable INT0
  sei();                                 // interrupts on
}

void loop() {
  // nothing here: the processor is free for other work
}
