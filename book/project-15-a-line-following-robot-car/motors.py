# motors.py
from machine import Pin, PWM


class Motor:
    def __init__(self, in1, in2, freq=20000):
        self.a = PWM(Pin(in1)); self.a.freq(freq)
        self.b = PWM(Pin(in2)); self.b.freq(freq)
        self.stop()

    def drive(self, speed):
        """speed from -1.0 (full reverse) to 1.0 (full forward)"""
        speed = max(-1.0, min(1.0, speed))
        duty = int(abs(speed) * 65535)
        if speed >= 0:
            self.a.duty_u16(duty); self.b.duty_u16(0)
        else:
            self.a.duty_u16(0); self.b.duty_u16(duty)

    def stop(self):
        self.a.duty_u16(0); self.b.duty_u16(0)
