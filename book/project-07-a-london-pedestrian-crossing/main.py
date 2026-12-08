from machine import Pin, PWM
import time

car_red, car_amber, car_green = Pin(18, Pin.OUT), Pin(19, Pin.OUT), Pin(20, Pin.OUT)
man_red, man_green = Pin(21, Pin.OUT), Pin(22, Pin.OUT)
button = Pin(14, Pin.IN, Pin.PULL_UP)
buzzer = PWM(Pin(16))
buzzer.freq(2400)

# how long each state lasts, in milliseconds
MIN_GREEN, AMBER, ALL_RED, WALK, FLASHING = 8000, 3000, 1500, 7000, 5000

state = "CARS_GO"
entered = time.ticks_ms()
requested = False


def go(new_state):
    global state, entered
    state = new_state
    entered = time.ticks_ms()
    print("->", new_state)


def lights(r, a, g, mr, mg):
    car_red.value(r); car_amber.value(a); car_green.value(g)
    man_red.value(mr); man_green.value(mg)


while True:
    now = time.ticks_ms()
    t = time.ticks_diff(now, entered)          # time spent in this state
    blink = (now // 400) % 2                   # 1 and 0 alternating every 0.4 s

    if button.value() == 0 and state == "CARS_GO":
        requested = True                       # remember the request

    if state == "CARS_GO":
        lights(0, 0, 1, 1, 0)
        if requested and t > MIN_GREEN:
            requested = False
            go("CARS_AMBER")
    elif state == "CARS_AMBER":
        lights(0, 1, 0, 1, 0)
        if t > AMBER:
            go("ALL_RED")
    elif state == "ALL_RED":
        lights(1, 0, 0, 1, 0)
        if t > ALL_RED:
            go("WALK")
    elif state == "WALK":
        lights(1, 0, 0, 0, 1)
        beeping = (now // 150) % 2             # fast pips while it is safe to cross
        buzzer.duty_u16(32768 if beeping else 0)
        if t > WALK:
            buzzer.duty_u16(0)
            go("FLASHING")
    elif state == "FLASHING":
        lights(0, blink, 0, 0, blink)          # flashing amber and flashing green man
        if t > FLASHING:
            go("CARS_GO")

    time.sleep_ms(5)
