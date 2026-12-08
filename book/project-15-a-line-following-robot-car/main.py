from machine import Pin
from motors import Motor
import time

left, right = Motor(18, 19), Motor(20, 21)
sensors = [Pin(p, Pin.IN) for p in (10, 11, 12)]
ON_LINE = 1          # change to 0 if your modules read 0 over black

BASE = 0.55          # cruising speed
KP = 0.35            # how hard to steer for each unit of error
last_error = 0

time.sleep(2)        # put it down on the line
while True:
    l, m, r = [s.value() == ON_LINE for s in sensors]
    if l and not r:
        error = -1 if m else -2          # line to the left
    elif r and not l:
        error = 1 if m else 2            # line to the right
    elif m:
        error = 0                        # centred
    else:
        error = 3 if last_error > 0 else -3   # line lost: keep turning towards where it was
    last_error = error
    turn = KP * error
    left.drive(BASE + turn)
    right.drive(BASE - turn)
    time.sleep_ms(5)
