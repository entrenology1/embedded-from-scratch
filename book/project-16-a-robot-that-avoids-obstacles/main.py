from machine import Pin, PWM, time_pulse_us
from motors import Motor
import time

left, right = Motor(18, 19), Motor(20, 21)
trig, echo = Pin(2, Pin.OUT, value=0), Pin(3, Pin.IN)
head = PWM(Pin(16)); head.freq(50)

CLEAR_CM = 25
SPEED = 0.5


def look(deg):
    us = 500 + 1900 * deg / 180
    head.duty_u16(int(us / 20000 * 65535))


def distance():
    best = []
    for _ in range(3):
        trig.value(1); time.sleep_us(10); trig.value(0)
        us = time_pulse_us(echo, 1, 25000)
        best.append(400 if us < 0 else us * 0.0343 / 2)   # no echo = far away
        time.sleep_ms(25)
    best.sort()
    return best[1]                     # median of three


def drive(l, r):
    left.drive(l); right.drive(r)


def spin(direction, ms):               # direction: -1 = left, 1 = right
    drive(0.5 * direction, -0.5 * direction)
    time.sleep_ms(ms)
    drive(0, 0)


state = "DRIVE"
look(90)
time.sleep(1)
while True:
    if state == "DRIVE":
        if distance() < CLEAR_CM:
            drive(0, 0)
            state = "LOOK"
        else:
            drive(SPEED, SPEED)
    elif state == "LOOK":
        look(160); time.sleep_ms(400); left_cm = distance()
        look(20);  time.sleep_ms(500); right_cm = distance()
        look(90);  time.sleep_ms(300)
        print("left %d cm, right %d cm" % (left_cm, right_cm))
        if left_cm < CLEAR_CM and right_cm < CLEAR_CM:
            state = "BACK"
        else:
            spin(-1 if left_cm > right_cm else 1, 350)
            state = "DRIVE"
    elif state == "BACK":
        drive(-0.45, -0.45); time.sleep_ms(600)
        spin(1, 800)                   # roughly a half turn
        state = "DRIVE"
    time.sleep_ms(20)
