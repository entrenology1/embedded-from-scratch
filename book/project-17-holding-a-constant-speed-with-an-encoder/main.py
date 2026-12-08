from machine import Pin
from motors import Motor
import time

motor = Motor(18, 19)
encoder = Pin(15, Pin.IN, Pin.PULL_UP)
SLOTS = 20
pulses = 0


def on_pulse(pin):            # the interrupt handler: keep it tiny
    global pulses
    pulses += 1


encoder.irq(trigger=Pin.IRQ_RISING, handler=on_pulse)

TARGET_RPM = 90
KP, KI, KD = 0.004, 0.010, 0.0
PERIOD_MS = 100

integral = 0.0
last_error = 0.0
last = time.ticks_ms()
while True:
    time.sleep_ms(PERIOD_MS)
    now = time.ticks_ms()
    dt = time.ticks_diff(now, last) / 1000
    last = now

    count, pulses = pulses, 0                  # read and reset the counter
    rpm = count / SLOTS / dt * 60

    error = TARGET_RPM - rpm
    integral += error * dt
    integral = max(-60, min(60, integral))     # anti-windup: do not let I grow forever
    derivative = (error - last_error) / dt
    last_error = error

    power = KP * error + KI * integral + KD * derivative
    power = max(0.0, min(1.0, power))
    motor.drive(power)
    print("target %d rpm, measured %5.1f rpm, power %.2f" % (TARGET_RPM, rpm, power))
