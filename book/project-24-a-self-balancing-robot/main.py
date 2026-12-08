from machine import I2C, Pin
from motors import Motor
import struct, math, time

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
MPU = 0x68
i2c.writeto_mem(MPU, 0x6B, b"\x00")             # wake up
i2c.writeto_mem(MPU, 0x1A, b"\x03")             # built-in low-pass filter, about 44 Hz
left, right = Motor(18, 19), Motor(20, 21)

KP, KI, KD = 0.060, 0.30, 0.0018                 # starting values: tune on your robot
TARGET = 0.0                                     # the angle at which it balances
DT_MS = 5                                        # 200 Hz control loop


def read():
    ax, ay, az, temp, gx, gy, gz = struct.unpack(">hhhhhhh", i2c.readfrom_mem(MPU, 0x3B, 14))
    accel_angle = math.degrees(math.atan2(ax, az))   # tilt forward and back
    gyro_rate = gy / 131.0                           # degrees per second
    return accel_angle, gyro_rate


print("Calibrating: keep the robot still and upright")
offset = 0
for _ in range(200):
    offset += read()[1]
    time.sleep_ms(3)
offset /= 200

angle = read()[0]
integral = 0.0
last_error = 0.0
next_t = time.ticks_add(time.ticks_ms(), DT_MS)
while True:
    while time.ticks_diff(next_t, time.ticks_ms()) > 0:
        pass                                     # wait for the next 5 ms slot
    next_t = time.ticks_add(next_t, DT_MS)
    dt = DT_MS / 1000

    accel_angle, rate = read()
    rate -= offset
    angle = 0.98 * (angle + rate * dt) + 0.02 * accel_angle

    if abs(angle) > 35:                          # fallen over: stop for safety
        left.stop(); right.stop()
        integral = 0
        continue

    error = angle - TARGET
    integral = max(-2, min(2, integral + error * dt))
    derivative = (error - last_error) / dt
    last_error = error
    power = KP * error + KI * integral + KD * derivative
    left.drive(power)
    right.drive(power)
