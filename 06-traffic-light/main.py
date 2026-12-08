# Project 6: A pedestrian crossing (a state machine without blocking delays)
# Board: Raspberry Pi Pico or Pico W (MicroPython)
# Wiring (each LED: long leg -> 330 ohm resistor -> pin, short leg -> GND):
#   red LED -> GP18, amber LED -> GP19, green LED -> GP20
#   button: one leg -> GP14, other leg -> GND
#
# This is the most important pattern in embedded programming. Instead of
# sleeping for 10 seconds (and ignoring the button while we sleep), the loop
# runs thousands of times a second and asks two questions: which state am I in,
# and has enough time passed to move to the next one?

from machine import Pin
import time

red, amber, green = Pin(18, Pin.OUT), Pin(19, Pin.OUT), Pin(20, Pin.OUT)
button = Pin(14, Pin.IN, Pin.PULL_UP)

# state name: (red, amber, green, seconds in this state, next state)
STATES = {
    "GREEN":        (0, 0, 1, None, "AMBER"),     # stays green until someone presses
    "AMBER":        (0, 1, 0, 3,    "RED"),
    "RED_WALK":     (1, 0, 0, 8,    "RED_AMBER"),
    "RED_AMBER":    (1, 1, 0, 2,    "GREEN"),
}
STATES["RED"] = (1, 0, 0, 1, "RED_WALK")

state = "GREEN"
entered = time.ticks_ms()
request = False

def show(name):
    r, a, g, _, _ = STATES[name]
    red.value(r); amber.value(a); green.value(g)
    print("state:", name)

show(state)

while True:
    now = time.ticks_ms()

    if button.value() == 0 and not request and state == "GREEN":
        request = True
        print("button pressed: crossing requested")

    _, _, _, duration, nxt = STATES[state]
    elapsed = time.ticks_diff(now, entered) / 1000

    ready = request if duration is None else elapsed >= duration
    if ready:
        if state == "GREEN":
            request = False
        state = nxt
        entered = now
        show(state)

    time.sleep_ms(5)
