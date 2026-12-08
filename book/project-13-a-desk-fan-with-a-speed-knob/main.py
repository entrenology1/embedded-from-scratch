from machine import ADC, Pin, PWM
import time

motor = PWM(Pin(17))
motor.freq(20000)               # 20 kHz: above hearing, so no whine
knob = ADC(27)

MIN_DUTY = 0.30                 # below this the motor hums but does not turn
RAMP_PER_STEP = 0.01            # how fast the speed may change every 10 ms
current = 0.0


def target_from_knob():
    k = knob.read_u16() / 65535
    if k < 0.05:
        return 0.0              # bottom 5 % of the knob means off
    return MIN_DUTY + (1 - MIN_DUTY) * (k - 0.05) / 0.95


while True:
    target = target_from_knob()
    if current < target:                        # soft start and soft stop
        current = min(target, current + RAMP_PER_STEP)
    elif current > target:
        current = max(target, current - RAMP_PER_STEP)
    if 0 < current < MIN_DUTY and target == 0:
        current = 0.0                           # do not linger in the dead zone
    motor.duty_u16(int(current * 65535))
    time.sleep_ms(10)
