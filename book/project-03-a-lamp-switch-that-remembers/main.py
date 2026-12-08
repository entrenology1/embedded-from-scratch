from machine import Pin
import time

led = Pin(15, Pin.OUT)
button = Pin(14, Pin.IN, Pin.PULL_UP)   # 1 = released, 0 = pressed

DEBOUNCE_MS = 30
stable = button.value()        # the last state we believed
last_change = time.ticks_ms()  # when the raw reading last changed
raw_last = stable

while True:
    raw = button.value()
    now = time.ticks_ms()
    if raw != raw_last:                      # the pin moved: restart the timer
        raw_last = raw
        last_change = now
    if time.ticks_diff(now, last_change) > DEBOUNCE_MS and raw != stable:
        stable = raw                         # it has been steady long enough
        if stable == 0:                      # a new press (released -> pressed)
            led.toggle()
            print("pressed, lamp is", "on" if led.value() else "off")
    time.sleep_ms(1)
