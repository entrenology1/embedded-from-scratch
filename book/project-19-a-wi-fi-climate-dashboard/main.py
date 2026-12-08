import network, socket, time, json, ntptime
from machine import Pin
import dht
import secrets

sensor = dht.DHT22(Pin(15))
led = Pin("LED", Pin.OUT)
reading = {"t": None, "h": None, "time": ""}


def connect():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(secrets.SSID, secrets.PASSWORD)
    for _ in range(30):                      # wait up to 15 seconds
        if wlan.isconnected():
            break
        led.toggle(); time.sleep(0.5)
    if not wlan.isconnected():
        raise RuntimeError("Wi-Fi failed: check secrets.py and use 2.4 GHz")
    led.on()
    return wlan.ifconfig()[0]


def update():
    try:
        sensor.measure()
        reading["t"], reading["h"] = sensor.temperature(), sensor.humidity()
        y, mo, d, h, mi, s = time.localtime()[:6]
        reading["time"] = "%04d-%02d-%02d %02d:%02d:%02d UTC" % (y, mo, d, h, mi, s)
    except OSError:
        pass


PAGE = """<!doctype html><html><head><meta name="viewport" content="width=device-width">
<title>Climate</title><style>body{font-family:sans-serif;text-align:center;margin-top:15vh}
b{font-size:4em;display:block}</style></head><body>
<p>Temperature</p><b id="t">-</b><p>Humidity</p><b id="h">-</b><p id="w"></p>
<script>async function r(){const d=await (await fetch('/data')).json();
t.textContent=d.t+' °C';h.textContent=d.h+' %';w.textContent=d.time}
r();setInterval(r,5000)</script></body></html>"""


def reply(client, status, ctype, body):
    client.send("HTTP/1.1 %s\r\nContent-Type: %s\r\nConnection: close\r\n\r\n" % (status, ctype))
    client.send(body)


ip = connect()
try:
    ntptime.settime()                        # set the clock from the internet (UTC)
except OSError:
    print("could not reach a time server; times will be wrong")
server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 80))
server.listen(2)
server.settimeout(2)                         # wake up every 2 s to read the sensor
print("Open http://%s" % ip)

while True:
    update()
    try:
        client, addr = server.accept()
    except OSError:
        continue                             # nobody visited: go and read the sensor again
    try:
        client.settimeout(3)
        request = client.recv(1024).decode()
        path = request.split(" ")[1] if " " in request else "/"
        if path == "/data":
            reply(client, "200 OK", "application/json", json.dumps(reading))
        elif path == "/":
            reply(client, "200 OK", "text/html", PAGE)
        else:
            reply(client, "404 Not Found", "text/plain", "not found")
    except OSError:
        pass
    finally:
        client.close()
