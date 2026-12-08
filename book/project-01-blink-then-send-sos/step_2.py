from machine import Pin
import time

led = Pin("LED", Pin.OUT)

while True:          # repeat forever
    led.toggle()     # if it is on, switch it off; if off, switch it on
    time.sleep(0.5)  # wait half a second
