import asyncio, bluetooth, time
import aioble
from motors import Motor

left, right = Motor(18, 19), Motor(20, 21)

UART = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")
RX = bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E")
TX = bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E")
service = aioble.Service(UART)
rx = aioble.Characteristic(service, RX, write=True, write_no_response=True, capture=True)
tx = aioble.Characteristic(service, TX, read=True, notify=True)
aioble.register_services(service)

SPEED, TURN = 0.6, 0.45
MOVES = {5: (SPEED, SPEED), 6: (-SPEED, -SPEED), 7: (-TURN, TURN), 8: (TURN, -TURN)}
held = set()
last_cmd = time.ticks_ms()


def apply():
    if not held:
        left.stop(); right.stop()
        return
    l, r = MOVES[max(held)]
    left.drive(l); right.drive(r)


async def receive():
    global last_cmd
    while True:
        _, data = await rx.written()
        last_cmd = time.ticks_ms()
        if len(data) >= 4 and data[0:2] == b"!B":
            button, pressed = data[2] - 48, data[3] == 49     # ASCII digits
            if button in MOVES:
                if pressed:
                    held.add(button)
                else:
                    held.discard(button)
                apply()


async def failsafe():
    while True:
        await asyncio.sleep_ms(100)
        if held and time.ticks_diff(time.ticks_ms(), last_cmd) > 500:
            held.clear()                     # no news for 0.5 s while moving: stop
            apply()


async def advertise():
    while True:
        connection = await aioble.advertise(250000, name="Entrenology-Bot", services=[UART])
        print("connected to", connection.device)
        async with connection:
            await connection.disconnected(timeout_ms=None)
        held.clear()
        apply()                              # lost the phone: stop at once
        print("disconnected")


async def main():
    await asyncio.gather(advertise(), receive(), failsafe())


asyncio.run(main())
