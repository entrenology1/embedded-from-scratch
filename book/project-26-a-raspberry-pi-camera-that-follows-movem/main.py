# main.py on the Pico: read "A:<angle>" lines and move the servo smoothly
import sys, select, time
from machine import Pin, PWM

servo = PWM(Pin(16)); servo.freq(50)
poll = select.poll()
poll.register(sys.stdin, select.POLLIN)
target, angle = 90.0, 90.0


def set_angle(a):
    us = 500 + 1900 * a / 180
    servo.duty_u16(int(us / 20000 * 65535))


buf = ""
while True:
    while poll.poll(0):                       # read every character waiting
        ch = sys.stdin.read(1)
        if ch == "\n":
            if buf.startswith("A:"):
                try:
                    target = max(0, min(180, float(buf[2:])))
                except ValueError:
                    pass
            buf = ""
        else:
            buf += ch
    angle += (target - angle) * 0.08          # smooth movement, as in Project 11
    set_angle(angle)
    time.sleep_ms(20)
