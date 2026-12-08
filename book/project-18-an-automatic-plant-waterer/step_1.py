from machine import ADC
import time
s = ADC(26)
while True:
    print(s.read_u16()); time.sleep(0.5)
