from machine import ADC, Pin
import time

sensor = ADC(26)
pump = Pin(17, Pin.OUT, value=0)
alarm = Pin(19, Pin.OUT)

DRY, WET = 50000, 22000          # your calibration readings
START_BELOW, STOP_ABOVE = 35, 55 # percent
DOSE_S = 4
SOAK_S = 600
MAX_FAILED_DOSES = 3


def moisture():
    total = 0
    for _ in range(32):
        total += sensor.read_u16()
        time.sleep_ms(5)
    raw = total / 32
    pct = (DRY - raw) / (DRY - WET) * 100
    return max(0, min(100, pct))


def water(seconds):
    pump.on()
    time.sleep(seconds)
    pump.off()


failed = 0
thirsty = False
while True:
    m = moisture()
    print("moisture %.0f %%" % m)
    if m < START_BELOW:
        thirsty = True
    elif m > STOP_ABOVE:
        thirsty = False

    if thirsty:
        before = m
        print("watering for", DOSE_S, "s")
        water(DOSE_S)
        time.sleep(SOAK_S)                       # let the water soak in
        after = moisture()
        if after - before < 2:                   # no change: something is wrong
            failed += 1
            print("dose had no effect (%d of %d)" % (failed, MAX_FAILED_DOSES))
        else:
            failed = 0
        if failed >= MAX_FAILED_DOSES:
            print("TANK EMPTY OR TUBE OUT - pump disabled")
            while True:                          # stay safe until someone checks
                alarm.toggle()
                time.sleep(0.5)
    else:
        time.sleep(60)
