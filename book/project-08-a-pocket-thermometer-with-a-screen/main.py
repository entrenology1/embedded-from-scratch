from machine import I2C, Pin
import dht, framebuf, ssd1306, time

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
sensor = dht.DHT22(Pin(15))


def big_text(text, x, y, scale):
    w = 8 * len(text)
    buf = framebuf.FrameBuffer(bytearray(w), w, 8, framebuf.MONO_HLSB)
    buf.text(text, 0, 0, 1)                       # draw at normal size
    for py in range(8):
        for px in range(w):
            if buf.pixel(px, py):                 # copy each lit pixel as a block
                oled.fill_rect(x + px * scale, y + py * scale, scale, scale, 1)


while True:
    try:
        sensor.measure()
        t, h = sensor.temperature(), sensor.humidity()
        oled.fill(0)
        oled.text("TEMPERATURE", 0, 0)
        big_text("%.1fC" % t, 0, 12, 3)           # 24 pixels tall
        oled.text("HUMIDITY %d%%" % h, 0, 48)
        oled.show()
        print(t, h)
    except OSError:
        print("sensor did not answer, trying again")
    time.sleep(2)
