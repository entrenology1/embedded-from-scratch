# Project 4: Read a temperature sensor and log it
# Board: Raspberry Pi Pico or Pico W (MicroPython)
# Wiring: none. The RP2040 chip has a small temperature sensor built in (ADC channel 4).
#
# It measures the temperature of the chip itself, so it reads a few degrees above
# the room once the board warms up. That is fine for learning how sensors, units,
# averaging and logging work. Swap in a real sensor later (see project 7 for I2C).

from machine import ADC
import time

sensor = ADC(4)
CONVERSION = 3.3 / 65535
SAMPLES = 16          # averaging several readings removes most of the noise

def read_celsius():
    total = 0
    for _ in range(SAMPLES):
        total += sensor.read_u16()
        time.sleep_ms(2)
    volts = (total / SAMPLES) * CONVERSION
    # Formula from the RP2040 datasheet: 27 C at 0.706 V, falling 1.721 mV per degree
    return 27 - (volts - 0.706) / 0.001721

start = time.ticks_ms()
lowest, highest = 1000.0, -1000.0

while True:
    c = read_celsius()
    f = c * 9 / 5 + 32
    lowest, highest = min(lowest, c), max(highest, c)
    seconds = time.ticks_diff(time.ticks_ms(), start) // 1000
    print("{:5d}s  {:5.1f} C  {:5.1f} F   (min {:.1f}  max {:.1f})".format(
        seconds, c, f, lowest, highest))
    time.sleep(2)
