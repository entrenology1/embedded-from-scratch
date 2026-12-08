from machine import Pin, PWM, time_pulse_us
import time

trig = Pin(2, Pin.OUT, value=0)
echo = Pin(3, Pin.IN)
buzzer = PWM(Pin(16))
buzzer.freq(2000)


def distance_cm():
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    us = time_pulse_us(echo, 1, 30000)         # wait at most 30 ms (about 5 m)
    if us < 0:
        return None                            # no echo: nothing in range
    return us * 0.0343 / 2


def median_distance():
    readings = []
    for _ in range(5):
        d = distance_cm()
        if d is not None:
            readings.append(d)
        time.sleep_ms(30)                      # let the previous echo die away
    if not readings:
        return None
    readings.sort()
    return readings[len(readings) // 2]        # the middle value ignores odd spikes


last_beep = time.ticks_ms()
while True:
    d = median_distance()
    now = time.ticks_ms()
    if d is None or d > 100:
        buzzer.duty_u16(0)                     # nothing close: silent
        gap = None
    elif d < 10:
        buzzer.duty_u16(32768)                 # too close: continuous tone
        gap = None
    else:
        gap = int(d * 8)                       # 100 cm -> 800 ms, 20 cm -> 160 ms
    if gap is not None and time.ticks_diff(now, last_beep) > gap:
        buzzer.duty_u16(32768)
        time.sleep_ms(40)
        buzzer.duty_u16(0)
        last_beep = now
    print(d)
