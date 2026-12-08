from machine import ADC, Pin, PWM
import time

knob = ADC(27)
led = PWM(Pin(15))
led.freq(1000)                 # 1000 cycles a second: no visible flicker

while True:
    position = knob.read_u16() / 65535       # 0.0 to 1.0
    brightness = position ** 2.2             # gamma correction for the eye
    led.duty_u16(int(brightness * 65535))
    time.sleep_ms(10)
