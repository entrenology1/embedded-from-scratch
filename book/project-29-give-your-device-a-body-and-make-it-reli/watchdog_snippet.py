from machine import WDT, reset_cause, WDT_RESET
import time

VERSION = "1.0.3"
wdt = WDT(timeout=8000)          # restart if not fed for 8 seconds (the original Pico allows at most about 8.3)


def log_fault(text):
    y, mo, d, h, mi, s = time.localtime()[:6]
    with open("faults.log", "a") as f:
        f.write("%04d-%02d-%02d %02d:%02d %s v%s\n" % (y, mo, d, h, mi, text, VERSION))


if reset_cause() == WDT_RESET:
    log_fault("restarted by watchdog")
print("Weather logger version", VERSION)

while True:
    wdt.feed()                   # "I am still alive"
    # ... read the sensor and log, as in Project 9 ...
    # any wait longer than 8 seconds must be split up and feed the watchdog in between
    for _ in range(6):
        time.sleep(5)
        wdt.feed()
