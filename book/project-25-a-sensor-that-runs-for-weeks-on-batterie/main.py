import network, time, machine
import requests
from machine import Pin
import dht
import secrets

PERIOD_S = 300                 # one reading every 5 minutes
BATCH = 6                      # send every 6 readings (every 30 minutes)
URL = "https://ntfy.sh/" + secrets.NTFY_TOPIC

sensor_power = Pin(14, Pin.OUT, value=0)
sensor = dht.DHT22(Pin(15))
batch = []


def read_sensor():
    sensor_power.on()
    time.sleep(2)              # the DHT22 needs 2 seconds after power-up
    try:
        sensor.measure()
        return sensor.temperature(), sensor.humidity()
    except OSError:
        return None
    finally:
        sensor_power.off()


def send(lines):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(secrets.SSID, secrets.PASSWORD)
    for _ in range(20):
        if wlan.isconnected():
            break
        time.sleep(0.5)
    ok = False
    if wlan.isconnected():
        try:
            r = requests.post(URL, data="\n".join(lines), headers={"Title": "Climate log"})
            ok = r.status_code == 200
            r.close()
        except OSError:
            pass
    wlan.disconnect()
    wlan.active(False)         # radio fully off before sleeping
    return ok


while True:
    value = read_sensor()
    if value:
        batch.append("%.1f C, %.0f %%" % value)
    if len(batch) >= BATCH:
        if send(batch):
            batch = []
        elif len(batch) > 48:
            batch = batch[-48:]   # never let memory grow without limit
    machine.lightsleep(PERIOD_S * 1000)
