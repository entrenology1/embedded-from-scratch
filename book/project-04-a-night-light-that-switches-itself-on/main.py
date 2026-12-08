from machine import ADC, Pin
import time

ldr = ADC(26)
lamp = Pin(15, Pin.OUT)

ON_BELOW = 15000    # darker than this: switch the lamp on
OFF_ABOVE = 22000   # brighter than this: switch it off


def light_level(samples=16):
    total = 0
    for _ in range(samples):          # average several readings to remove noise
        total += ldr.read_u16()
    return total // samples


while True:
    level = light_level()
    if lamp.value() == 0 and level < ON_BELOW:
        lamp.on()
    elif lamp.value() == 1 and level > OFF_ABOVE:
        lamp.off()
    print(level, "lamp on" if lamp.value() else "lamp off")
    time.sleep(0.2)
