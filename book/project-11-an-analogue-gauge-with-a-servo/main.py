from machine import Pin, PWM
import dht, time

servo = PWM(Pin(16))
servo.freq(50)
sensor = dht.DHT22(Pin(15))

MIN_US, MAX_US = 500, 2400        # calibrate these for your servo
T_LOW, T_HIGH = 10, 35            # the temperature range printed on the dial


def set_angle(deg):
    deg = max(0, min(180, deg))
    us = MIN_US + (MAX_US - MIN_US) * deg / 180
    servo.duty_u16(int(us / 20000 * 65535))


def temp_to_angle(t):
    return (t - T_LOW) / (T_HIGH - T_LOW) * 180   # map 10..35 C onto 0..180 degrees


angle = 90.0
set_angle(angle)
target = angle
last_read = time.ticks_add(time.ticks_ms(), -2000)
while True:
    if time.ticks_diff(time.ticks_ms(), last_read) >= 2000:
        last_read = time.ticks_ms()
        try:
            sensor.measure()
            target = temp_to_angle(sensor.temperature())
            print(sensor.temperature(), "C ->", round(target), "degrees")
        except OSError:
            pass
    angle += (target - angle) * 0.05            # move 5 % of the way each step
    set_angle(180 - angle)                      # flip so hotter turns clockwise
    time.sleep_ms(20)
