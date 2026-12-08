from machine import Pin, PWM
import hashlib, binascii, os, time

KEYS = ["123A", "456B", "789C", "*0#D"]
rows = [Pin(p, Pin.OUT, value=1) for p in (6, 7, 8, 9)]
cols = [Pin(p, Pin.IN, Pin.PULL_UP) for p in (10, 11, 12, 13)]
green, red = Pin(18, Pin.OUT), Pin(19, Pin.OUT)
servo = PWM(Pin(16))
servo.freq(50)
CODE_FILE = "code.txt"


def bolt(locked):
    us = 1000 if locked else 2000
    servo.duty_u16(int(us / 20000 * 65535))


def hash_code(code):
    return binascii.hexlify(hashlib.sha256(code.encode()).digest()).decode()


def saved_hash():
    if CODE_FILE in os.listdir():
        return open(CODE_FILE).read().strip()
    return hash_code("1234")                     # factory default


def scan():
    for r, row in enumerate(rows):
        row.value(0)                             # activate one row
        for c, col in enumerate(cols):
            if col.value() == 0:
                row.value(1)
                return KEYS[r][c]
        row.value(1)
    return None


def get_key():
    while True:                                  # wait for a press...
        k = scan()
        if k:
            break
        time.sleep_ms(10)
    time.sleep_ms(30)                            # debounce
    while scan():                                # ...and for its release
        time.sleep_ms(10)
    return k


def read_code(prompt):
    print(prompt)
    typed = ""
    while True:
        k = get_key()
        if k == "#":
            return typed
        if k == "*":
            typed = ""
            print("cleared")
        elif k.isdigit() and len(typed) < 8:
            typed += k
            print("*" * len(typed))


def flash(led, times):
    for _ in range(times):
        led.on(); time.sleep(0.1); led.off(); time.sleep(0.1)


bolt(True)
fails = 0
while True:
    code = read_code("Enter code, then #")
    if hash_code(code) == saved_hash():
        fails = 0
        green.on(); bolt(False)
        print("Open. Press A to change the code, any other key to lock.")
        if get_key() == "A":
            new = read_code("New code (4 to 8 digits), then #")
            if 4 <= len(new) <= 8 and read_code("Repeat it, then #") == new:
                with open(CODE_FILE, "w") as f:
                    f.write(hash_code(new))
                print("Code changed")
                flash(green, 3)
            else:
                print("Codes did not match, nothing changed")
                flash(red, 3)
        bolt(True); green.off()
    else:
        fails += 1
        print("Wrong code")
        flash(red, 2)
        if fails >= 3:
            print("Locked for 30 seconds")
            red.on(); time.sleep(30); red.off()
            fails = 0
