from machine import Pin
import time

coils = [Pin(p, Pin.OUT) for p in (2, 3, 4, 5)]
button = Pin(14, Pin.IN, Pin.PULL_UP)
HALF_STEPS = [(1,0,0,0), (1,1,0,0), (0,1,0,0), (0,1,1,0),
              (0,0,1,0), (0,0,1,1), (0,0,0,1), (1,0,0,1)]
STEPS_PER_REV = 4076             # measured gear ratio of the 28BYJ-48
FAST_US, SLOW_US = 1200, 4000    # shortest and longest delay between steps
phase = 0


def step(direction):
    global phase
    phase = (phase + direction) % 8
    for pin, v in zip(coils, HALF_STEPS[phase]):
        pin.value(v)


def release():
    for pin in coils:
        pin.value(0)            # no current: the motor stays cool when idle


def move(steps):
    direction = 1 if steps > 0 else -1
    steps = abs(steps)
    ramp = min(400, steps // 2)                  # steps used to speed up and to slow down
    for i in range(steps):
        edge = min(i, steps - 1 - i)             # distance from the nearest end
        if edge < ramp:
            delay = SLOW_US - (SLOW_US - FAST_US) * edge // ramp
        else:
            delay = FAST_US
        step(direction)
        time.sleep_us(delay)


def photo_run(positions=24, pause_s=2):
    done = 0
    for n in range(positions):
        target = (n + 1) * STEPS_PER_REV // positions   # no rounding drift
        move(target - done)
        done = target
        print("position %d of %d - take your photo" % (n + 1, positions))
        time.sleep(pause_s)
    release()


print("Press the button to start a 360-degree run")
while True:
    if button.value() == 0:
        photo_run()
    time.sleep_ms(20)
