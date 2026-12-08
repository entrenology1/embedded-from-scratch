from machine import ADC
import time

ldr = ADC(26)
while True:
    print(ldr.read_u16())
    time.sleep(0.3)
