# Project 1: Blink
# Board: Raspberry Pi Pico or Pico W (MicroPython)
# Wiring: none. We use the LED that is already on the board.
#
# What it does: switches the on-board LED on and off once per second,
# and prints what it is doing so you can watch it in the Thonny shell.

from machine import Pin
import time

led = Pin("LED", Pin.OUT)   # "LED" works on both the Pico and the Pico W

count = 0
while True:
    led.value(1)            # 1 = on (3.3 volts on the pin)
    print("LED on ", count)
    time.sleep(0.5)         # wait half a second

    led.value(0)            # 0 = off (0 volts)
    print("LED off", count)
    time.sleep(0.5)

    count += 1
