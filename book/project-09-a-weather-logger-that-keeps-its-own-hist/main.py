from machine import Pin
import dht, os, time

sensor = dht.DHT22(Pin(15))
FILE = "log.csv"
INTERVAL_S = 60

if FILE not in os.listdir():                    # write the header only once
    with open(FILE, "w") as f:
        f.write("date,time,temperature_c,humidity_pct\n")


def free_kb():
    s = os.statvfs("/")
    return s[0] * s[3] // 1024                  # block size x free blocks


print("Free space: %d KB" % free_kb())
while True:
    try:
        sensor.measure()
        y, mo, d, h, mi, s = time.localtime()[:6]
        line = "%04d-%02d-%02d,%02d:%02d:%02d,%.1f,%.1f\n" % (
            y, mo, d, h, mi, s, sensor.temperature(), sensor.humidity())
        with open(FILE, "a") as f:              # "a" adds to the end
            f.write(line)
            f.flush()
        print(line, end="")
    except OSError as e:
        print("reading failed:", e)
    if free_kb() < 50:                          # never fill the flash completely
        print("Storage almost full, stopping")
        break
    time.sleep(INTERVAL_S)
