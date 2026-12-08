# Project 5: Control a servo motor with a knob
# Board: Raspberry Pi Pico or Pico W (MicroPython)
# Wiring (SG90 micro servo):
#   brown/black wire -> GND, red wire -> VBUS (pin 40, 5 V from USB), orange/yellow -> GP16.
#   Potentiometer: outer legs to 3V3 and GND, middle leg to GP26 (ADC0).
#
# A hobby servo listens to a pulse sent 50 times a second. A pulse of about
# 0.5 ms means 0 degrees, 1.5 ms means 90 degrees and 2.5 ms means 180 degrees.
# Important: never power a servo from the 3V3 pin. Motors pull current spikes
# that can reset the board.

from machine import Pin, ADC, PWM
import time

servo = PWM(Pin(16))
servo.freq(50)                      # 50 pulses per second = one every 20 ms
knob = ADC(26)

MIN_US, MAX_US = 500, 2500          # pulse width for 0 and 180 degrees

def set_angle(degrees):
    degrees = max(0, min(180, degrees))
    pulse_us = MIN_US + (MAX_US - MIN_US) * degrees / 180
    servo.duty_ns(int(pulse_us * 1000))

last = -100                         # forces the first reading to move the servo
while True:
    angle = knob.read_u16() * 180 // 65535
    if abs(angle - last) >= 2:      # ignore tiny changes, so the servo does not jitter
        set_angle(angle)
        print("angle:", angle)
        last = angle
    time.sleep_ms(20)
