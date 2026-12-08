# Project 7: Find every I2C device on the bus
# Board: Raspberry Pi Pico or Pico W (MicroPython)
# Wiring (any I2C module, for example a BME280 sensor or an SSD1306 OLED screen):
#   VCC -> 3V3, GND -> GND, SDA -> GP4, SCL -> GP5
#
# I2C lets dozens of chips share just two wires. Each chip has an address,
# like a house number on a street. This scanner knocks on all 112 possible
# doors and tells you who answered. It is the first thing to run whenever a
# new sensor "does not work".

from machine import Pin, I2C

KNOWN = {
    0x3C: "SSD1306 OLED screen",
    0x3D: "SSD1306 OLED screen (alternative address)",
    0x76: "BME280 / BMP280 temperature and pressure sensor",
    0x77: "BME280 / BMP280 (alternative address)",
    0x68: "MPU-6050 motion sensor or DS3231 real-time clock",
    0x23: "BH1750 light sensor",
    0x27: "LCD backpack (PCF8574)",
    0x40: "INA219 current sensor or PCA9685 servo driver",
    0x48: "ADS1115 analog-to-digital converter",
}

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000)
found = i2c.scan()

if not found:
    print("No devices found. Check: power (3V3 and GND), SDA on GP4, SCL on GP5,")
    print("and that the wires are pushed fully into the breadboard.")
else:
    print("Found", len(found), "device(s):")
    for address in found:
        print("  0x{:02X}  {}".format(address, KNOWN.get(address, "unknown device")))
