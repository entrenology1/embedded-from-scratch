from machine import Pin
import time

led = Pin("LED", Pin.OUT)
UNIT = 0.15          # length of one Morse "dot" in seconds


def flash(units):
    led.on()
    time.sleep(units * UNIT)
    led.off()
    time.sleep(UNIT)           # gap between flashes inside a letter


def letter(pattern):
    for symbol in pattern:
        flash(1 if symbol == "." else 3)
    time.sleep(2 * UNIT)       # extra gap after a letter (3 units in total)


while True:
    letter("...")   # S
    letter("---")   # O
    letter("...")   # S
    time.sleep(7 * UNIT)       # gap between words
