# Project 3: A dimmer (analog input -> PWM output)
# Board: Raspberry Pi Pico or Pico W (MicroPython)
# Wiring:
#   Potentiometer: outer legs to 3V3 (pin 36) and GND, middle leg to GP26 (ADC0).
#   LED: long leg -> 330 ohm resistor -> GP15, short leg -> GND.
#
# The ADC turns the knob's voltage (0 to 3.3 V) into a number from 0 to 65535.
# PWM switches the LED on and off 1,000 times a second; the share of time it is
# on (the duty cycle) decides how bright it looks to your eye.

from machine import Pin, ADC, PWM
import time

knob = ADC(26)
led = PWM(Pin(15))
led.freq(1000)

while True:
    raw = knob.read_u16()                 # 0 ... 65535
    led.duty_u16(raw)                     # same range, so we can pass it straight on
    volts = raw * 3.3 / 65535
    percent = raw * 100 // 65535
    print("knob: {:5d}   {:.2f} V   brightness {:3d}%".format(raw, volts, percent))
    time.sleep(0.1)
