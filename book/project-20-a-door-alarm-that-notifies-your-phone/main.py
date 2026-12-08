import network, time
import requests                       # included in the Pico W firmware
from machine import Pin, PWM
import secrets

door = Pin(14, Pin.IN, Pin.PULL_UP)   # 0 = closed (magnet near), 1 = open
led = Pin("LED", Pin.OUT)
wlan = network.WLAN(network.STA_IF)
COOLDOWN_S = 60                       # at most one alert per minute
URL = "https://ntfy.sh/" + secrets.NTFY_TOPIC


def ensure_wifi():
    if wlan.isconnected():
        return True
    wlan.active(True)
    wlan.connect(secrets.SSID, secrets.PASSWORD)
    for _ in range(20):
        if wlan.isconnected():
            print("Wi-Fi connected", wlan.ifconfig()[0])
            return True
        time.sleep(0.5)
    print("Wi-Fi not available, will retry")
    return False


def notify(text):
    if not ensure_wifi():
        return False
    try:
        r = requests.post(URL, data=text, headers={"Title": "Front door", "Priority": "high"})
        ok = r.status_code == 200
        r.close()
        return ok
    except OSError as e:
        print("send failed:", e)
        return False


ensure_wifi()
last_alert = time.ticks_add(time.ticks_ms(), -COOLDOWN_S * 1000)
pending = False
was_open = door.value()
while True:
    is_open = door.value()
    if is_open and not was_open:
        time.sleep_ms(50)                     # debounce: still open after 50 ms?
        if door.value():
            print("door opened")
            pending = True
    was_open = is_open

    cooled = time.ticks_diff(time.ticks_ms(), last_alert) > COOLDOWN_S * 1000
    if pending and cooled:
        if notify("The front door was opened"):
            last_alert = time.ticks_ms()
            pending = False
        else:
            time.sleep(5)                     # try again in a few seconds
    led.value(is_open)
    time.sleep_ms(20)
