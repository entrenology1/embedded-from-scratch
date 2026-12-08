# plotter.py: a minimal G-code interpreter for a 2-axis pen plotter
from machine import Pin, PWM
import time

STEPS_PER_MM = 80
step_x, dir_x = Pin(2, Pin.OUT), Pin(3, Pin.OUT)
step_y, dir_y = Pin(4, Pin.OUT), Pin(5, Pin.OUT)
enable = Pin(6, Pin.OUT, value=1)          # 1 = motors off
pen = PWM(Pin(16)); pen.freq(50)
PEN_UP_US, PEN_DOWN_US = 1300, 1700        # adjust for your pen holder

pos = [0, 0]                               # current position in steps
feed = 1500                                # mm per minute
absolute = True


def pen_to(us):
    pen.duty_u16(int(us / 20000 * 65535))
    time.sleep_ms(250)                     # give the pen time to move


def line_to(x_mm, y_mm, rate):
    tx, ty = round(x_mm * STEPS_PER_MM), round(y_mm * STEPS_PER_MM)
    dx, dy = tx - pos[0], ty - pos[1]
    dir_x.value(dx > 0); dir_y.value(dy > 0)
    ax, ay = abs(dx), abs(dy)
    n = max(ax, ay)
    if n == 0:
        return
    length_mm = (dx * dx + dy * dy) ** 0.5 / STEPS_PER_MM
    delay_us = int(length_mm / (rate / 60) * 1000000 / n)   # time per step along the main axis
    delay_us = max(delay_us, 100)
    ex = ey = n // 2                        # Bresenham error terms
    for _ in range(n):
        ex -= ax
        ey -= ay
        if ex < 0:
            step_x.value(1); ex += n
        if ey < 0:
            step_y.value(1); ey += n
        time.sleep_us(2)                    # the A4988 needs a pulse of at least 1 us
        step_x.value(0); step_y.value(0)
        time.sleep_us(delay_us)
    pos[0], pos[1] = tx, ty


def parse(line):
    words = {}
    for w in line.split(";")[0].upper().split():   # drop comments after ";"
        if len(w) > 1:
            try:
                words[w[0]] = float(w[1:])
            except ValueError:
                pass
    return words


def run_line(line):
    global feed, absolute
    w = parse(line)
    g, m = w.get("G"), w.get("M")
    if g in (0, 1):
        if "F" in w:
            feed = w["F"]
        cur = (pos[0] / STEPS_PER_MM, pos[1] / STEPS_PER_MM)
        x = w.get("X", cur[0] if absolute else 0)
        y = w.get("Y", cur[1] if absolute else 0)
        if not absolute:
            x, y = cur[0] + x, cur[1] + y
        line_to(x, y, 3000 if g == 0 else feed)
    elif g == 28:                          # no end stops: "home" is where we started
        pen_to(PEN_UP_US)
        line_to(0, 0, 3000)
    elif g == 90:
        absolute = True
    elif g == 91:
        absolute = False
    elif m == 3:
        pen_to(PEN_DOWN_US)
    elif m == 5:
        pen_to(PEN_UP_US)


def plot_file(name):
    enable.value(0)                        # motors on
    pen_to(PEN_UP_US)
    with open(name) as f:
        for n, line in enumerate(f, 1):
            run_line(line)
            if n % 20 == 0:
                print("line", n)
    pen_to(PEN_UP_US)
    line_to(0, 0, 3000)
    enable.value(1)                        # motors off: they stay cool


plot_file("drawing.gcode")
