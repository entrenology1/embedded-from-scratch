# Hardware From Scratch: code for all 30 projects

This folder holds the complete code from the book *Hardware From Scratch* by Entrenology, one folder per project. Open a project in Thonny (MicroPython) or the Arduino IDE (`.ino` sketches). Files called `step_1.py`, `step_2.py` are the short test programs from the book's step-by-step sections; `main.py` is the finished project. Projects 16, 17, 24 and 27 also need `motors.py` from Project 15 saved on the Pico.

For projects that use Wi-Fi, copy `secrets.example.py` to the Pico as `secrets.py` and fill in your own details. Never commit your real `secrets.py`.

Project 28 (circuit board design) has no code: everything happens in KiCad, step by step in the book.

- **Project 1: Blink, then send SOS** ([project-01-blink-then-send-sos](project-01-blink-then-send-sos)): `step_1.py`, `step_2.py`, `main.py`
- **Project 2: Your first real circuit** ([project-02-your-first-real-circuit](project-02-your-first-real-circuit)): `main.py`
- **Project 3: A lamp switch that remembers** ([project-03-a-lamp-switch-that-remembers](project-03-a-lamp-switch-that-remembers)): `main.py`
- **Project 4: A night light that switches itself on** ([project-04-a-night-light-that-switches-itself-on](project-04-a-night-light-that-switches-itself-on)): `step_1.py`, `main.py`
- **Project 5: A dimmer knob** ([project-05-a-dimmer-knob](project-05-a-dimmer-knob)): `main.py`
- **Project 6: A two-player reaction game** ([project-06-a-two-player-reaction-game](project-06-a-two-player-reaction-game)): `main.py`
- **Project 7: A London pedestrian crossing** ([project-07-a-london-pedestrian-crossing](project-07-a-london-pedestrian-crossing)): `main.py`
- **Project 8: A pocket thermometer with a screen** ([project-08-a-pocket-thermometer-with-a-screen](project-08-a-pocket-thermometer-with-a-screen)): `step_1.py`, `step_2.py`, `main.py`
- **Project 9: A weather logger that keeps its own history** ([project-09-a-weather-logger-that-keeps-its-own-hist](project-09-a-weather-logger-that-keeps-its-own-hist)): `main.py`
- **Project 10: A parking sensor that beeps faster** ([project-10-a-parking-sensor-that-beeps-faster](project-10-a-parking-sensor-that-beeps-faster)): `main.py`
- **Project 11: An analogue gauge with a servo** ([project-11-an-analogue-gauge-with-a-servo](project-11-an-analogue-gauge-with-a-servo)): `main.py`
- **Project 12: A keypad safe with a secret code** ([project-12-a-keypad-safe-with-a-secret-code](project-12-a-keypad-safe-with-a-secret-code)): `main.py`
- **Project 13: A desk fan with a speed knob** ([project-13-a-desk-fan-with-a-speed-knob](project-13-a-desk-fan-with-a-speed-knob)): `main.py`
- **Project 14: A turntable for 360-degree product photos** ([project-14-a-turntable-for-360-degree-product-photo](project-14-a-turntable-for-360-degree-product-photo)): `main.py`
- **Project 15: A line-following robot car** ([project-15-a-line-following-robot-car](project-15-a-line-following-robot-car)): `motors.py`, `main.py`
- **Project 16: A robot that avoids obstacles** ([project-16-a-robot-that-avoids-obstacles](project-16-a-robot-that-avoids-obstacles)): `main.py`
- **Project 17: Holding a constant speed with an encoder and PID** ([project-17-holding-a-constant-speed-with-an-encoder](project-17-holding-a-constant-speed-with-an-encoder)): `main.py`
- **Project 18: An automatic plant waterer** ([project-18-an-automatic-plant-waterer](project-18-an-automatic-plant-waterer)): `step_1.py`, `main.py`
- **Project 19: A Wi-Fi climate dashboard** ([project-19-a-wi-fi-climate-dashboard](project-19-a-wi-fi-climate-dashboard)): `secrets.example.py`, `main.py`
- **Project 20: A door alarm that notifies your phone** ([project-20-a-door-alarm-that-notifies-your-phone](project-20-a-door-alarm-that-notifies-your-phone)): `secrets.example.py`, `main.py`
- **Project 21: A tachometer that counts with interrupts** ([project-21-a-tachometer-that-counts-with-interrupts](project-21-a-tachometer-that-counts-with-interrupts)): `main.py`
- **Project 22: Bare-metal C on an Arduino Uno** ([project-22-bare-metal-c-on-an-arduino-uno](project-22-bare-metal-c-on-an-arduino-uno)): `sketch_1/sketch_1.ino`, `sketch_2/sketch_2.ino`, `sketch_3/sketch_3.ino`
- **Project 23: Multitasking with FreeRTOS on an ESP32** ([project-23-multitasking-with-freertos-on-an-esp32](project-23-multitasking-with-freertos-on-an-esp32)): `sketch_1/sketch_1.ino`
- **Project 24: A self-balancing robot** ([project-24-a-self-balancing-robot](project-24-a-self-balancing-robot)): `main.py`
- **Project 25: A sensor that runs for weeks on batteries** ([project-25-a-sensor-that-runs-for-weeks-on-batterie](project-25-a-sensor-that-runs-for-weeks-on-batterie)): `main.py`
- **Project 26: A Raspberry Pi camera that follows movement** ([project-26-a-raspberry-pi-camera-that-follows-movem](project-26-a-raspberry-pi-camera-that-follows-movem)): `main.py`, `tracker.py`
- **Project 27: Drive your robot from your phone over Bluetooth** ([project-27-drive-your-robot-from-your-phone-over-bl](project-27-drive-your-robot-from-your-phone-over-bl)): `main.py`
- **Project 28: Design your own circuit board** ([project-28-design-your-own-circuit-board](project-28-design-your-own-circuit-board)): design project, no code
- **Project 29: Give your device a body and make it reliable** ([project-29-give-your-device-a-body-and-make-it-reli](project-29-give-your-device-a-body-and-make-it-reli)): `weather-box.scad`, `watchdog_snippet.py` (parts to add to your Project 9 logger)
- **Project 30: The capstone, a drawing robot that reads G-code** ([project-30-the-capstone-a-drawing-robot-that-reads](project-30-the-capstone-a-drawing-robot-that-reads)): `plotter.py`, `make_star.py`
