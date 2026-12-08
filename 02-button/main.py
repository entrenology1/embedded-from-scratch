# Project 2: A button that toggles an LED (with debouncing)
# Board: Raspberry Pi Pico or Pico W (MicroPython)
# Wiring:
#   Button: one leg to GP14, the other leg to any GND pin.
#   LED: long leg -> 330 ohm resistor -> GP15, short leg -> GND.
#
# Why debouncing matters: the metal contacts inside a button bounce for a few
# milliseconds when you press it, so the chip sees on-off-on-off. Without the
# check below, one press could toggle the LED three or four times.

from machine import Pin
import time

button = Pin(14, Pin.IN, Pin.PULL_UP)   # reads 1 when released, 0 when pressed
led = Pin(15, Pin.OUT)

DEBOUNCE_MS = 30
last_state = button.value()
last_change = time.ticks_ms()
led_on = False

print("Press the button to toggle the LED.")

while True:
    state = button.value()
    now = time.ticks_ms()

    if state != last_state and time.ticks_diff(now, last_change) > DEBOUNCE_MS:
        last_change = now
        last_state = state
        if state == 0:                  # 0 means pressed, because of the pull-up
            led_on = not led_on
            led.value(led_on)
            print("Pressed -> LED", "on" if led_on else "off")

    time.sleep_ms(1)
