from machine import Pin
import time
import random

led = Pin(15, Pin.OUT)
p1 = Pin(14, Pin.IN, Pin.PULL_UP)
p2 = Pin(13, Pin.IN, Pin.PULL_UP)
score = [0, 0]


def wait_release():
    while p1.value() == 0 or p2.value() == 0:
        time.sleep_ms(10)


def play_round():
    led.off()
    wait_release()
    print("Get ready...")
    delay = random.randint(2000, 5000)          # random wait in ms
    start = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), start) < delay:
        if p1.value() == 0:
            return 1, None                      # player 1 jumped the gun
        if p2.value() == 0:
            return 0, None                      # player 2 jumped the gun
    led.on()
    t0 = time.ticks_us()
    while True:
        a, b = p1.value(), p2.value()           # read both at the same moment
        if a == 0 or b == 0:
            ms = time.ticks_diff(time.ticks_us(), t0) / 1000
            if a == 0 and b == 0:
                return -1, ms                   # a perfect draw
            return (0 if a == 0 else 1), ms


while True:
    winner, ms = play_round()
    if ms is None:
        print("False start! Point to player", winner + 1)
    elif winner == -1:
        print("A draw at %.1f ms!" % ms)
        continue
    else:
        print("Player %d wins in %.1f ms" % (winner + 1, ms))
    score[winner] += 1
    print("Score: %d - %d" % (score[0], score[1]))
    for _ in range(3):                         # celebrate
        led.toggle()
        time.sleep(0.15)
    time.sleep(1.5)
