from machine import Pin
import time, micropython

micropython.alloc_emergency_exception_buf(100)   # lets errors inside interrupts be reported

hall = Pin(15, Pin.IN, Pin.PULL_UP)
MAGNETS = 1                     # magnets per revolution
N = 8                           # how many gaps to average
gaps = [0] * N                  # created once, never inside the handler
index = 0
last_us = 0
new_pulse = False


def on_magnet(pin):
    global last_us, index, new_pulse
    now = time.ticks_us()
    if last_us:
        gaps[index] = time.ticks_diff(now, last_us)
        index = (index + 1) % N
    last_us = now
    new_pulse = True


hall.irq(trigger=Pin.IRQ_FALLING, handler=on_magnet)

while True:
    time.sleep_ms(250)
    stopped = last_us == 0 or time.ticks_diff(time.ticks_us(), last_us) > 2000000
    valid = [g for g in gaps if g > 0]
    if stopped or not valid:
        print("0 rpm")
        continue
    avg_us = sum(valid) / len(valid)
    rpm = 60000000 / (avg_us * MAGNETS)
    print("%.0f rpm" % rpm)
