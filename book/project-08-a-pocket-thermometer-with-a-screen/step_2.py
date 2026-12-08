from machine import I2C, Pin
import ssd1306
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
oled.text("Hello, London", 0, 0)
oled.show()
