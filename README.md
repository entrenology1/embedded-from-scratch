# Embedded From Scratch 🔌

The code for the Entrenology carousel and free guide **"Embedded Systems & Hardware Roadmap: How to Code Microcontrollers"**.

Seven small projects that take you from your very first blinking light to the pattern that runs inside traffic lights, washing machines and robots. Every project comes in two versions, so you can use whichever board you have:

- `main.py` for the **Raspberry Pi Pico or Pico W**, written in MicroPython
- a sketch in its own folder (for example `blink_arduino/blink_arduino.ino`) for the **Arduino Uno**, written in Arduino C++

## The projects

| Folder | What you build | What you learn |
|---|---|---|
| `01-blink` | Blink the LED on the board | Your first program on a chip, outputs, timing |
| `02-button` | A button that toggles a light | Inputs, pull-up resistors, debouncing |
| `03-dimmer` | A knob that dims an LED | Analog input (ADC) and PWM output |
| `04-temperature` | A temperature logger | Sensors, unit conversion, averaging noise away |
| `05-servo` | A knob that steers a servo motor | Pulse widths, motor power, your first moving part |
| `06-traffic-light` | A pedestrian crossing | State machines without blocking delays, the core of embedded programming |
| `07-i2c-scanner` | Find every chip on an I2C bus | How sensors and screens talk to your board |

Each file starts with a short comment that shows exactly how to wire it.

### The book's 30 projects

The [`book`](book) folder holds the complete code for all 30 projects in **Hardware From Scratch**, from Project 1 (blink, then SOS) to Project 30 (a drawing robot that reads G-code), one folder per project. See [`book/README.md`](book/README.md) for the list.

## What you need

- A **Raspberry Pi Pico** (about $4–6) or an **Arduino Uno** (about $25 for the official board), and a USB cable that carries data, not only power
- A breadboard, a few jumper wires, 2–3 LEDs, some 220–330 ohm resistors, one push button and one 10k potentiometer
- For project 5, an SG90 micro servo. For project 7, any I2C module (for example a BME280 sensor or an SSD1306 OLED screen)

A basic starter kit with all of this costs about $15–30.

## Setup

### 🟢 Raspberry Pi Pico (MicroPython), on Windows, Mac and Linux

1. **Install Thonny** from [thonny.org](https://thonny.org). It is a free editor made for beginners, and it works the same way on Windows, Mac and Linux.
2. **Put MicroPython on the Pico.** Hold down the white **BOOTSEL** button on the Pico, plug it into your computer, then let go. In Thonny, click the bottom-right corner of the window, choose **Install MicroPython…**, pick **Raspberry Pi Pico** (or **Pico W**), and click **Install**.
3. **Get this code.** Click the green **Code** button at the top of this page, then **Download ZIP**, and unzip it.
4. **Run a project.** In Thonny, open `01-blink/main.py` and click the green **Run** button. The LED on the board starts blinking, and the shell at the bottom shows `LED on 0`, `LED off 0`, and so on.
5. **To make a project start by itself** when the Pico is powered from a charger or a battery, use **File → Save as… → Raspberry Pi Pico** and save it with the name `main.py`.

### 🔵 Arduino Uno (Arduino C++), on Windows, Mac and Linux

1. **Install the Arduino IDE** from [arduino.cc/en/software](https://www.arduino.cc/en/software).
2. **Get this code** with **Code → Download ZIP**, and unzip it.
3. Open a sketch, for example `01-blink/blink_arduino/blink_arduino.ino`.
4. Choose **Tools → Board → Arduino Uno**, then **Tools → Port** and pick the port that appeared when you plugged the board in.
5. Click the **Upload** arrow. Then open **Tools → Serial Monitor** and set it to **115200 baud** to see the messages.

## If you get stuck 🛠️

**Thonny says "Couldn't find the device" or the Pico does not appear.**
Many USB cables only carry power. Try another cable, ideally the one that came with a phone. Then unplug the Pico and plug it in again.

**The Pico appears as a USB drive called RPI-RP2 and nothing runs.**
It is waiting for firmware. Install MicroPython with Thonny as in step 2 above.

**`ImportError: no module named 'machine'`**
You are running the file with normal Python on your computer instead of on the Pico. In Thonny, check that the bottom-right corner says **MicroPython (Raspberry Pi Pico)**.

**`ValueError: invalid pin` with Pin("LED")**
Your MicroPython firmware is old. Install the latest version from Thonny (step 2), or use `Pin(25, Pin.OUT)` on an original Pico.

**Arduino: "Port not found" or the Port menu is greyed out.**
Try another USB cable and another USB socket. On Windows, some cheaper boards with a CH340 chip need the CH340 driver from the board seller.

**Arduino: `avrdude: stk500_recv(): programmer is not responding`**
The wrong board or port is selected, or something is connected to pins 0 and 1. Check **Tools → Board** and **Tools → Port**, and unplug any wires from pins 0 and 1 while you upload.

**The LED does not light up.**
LEDs only work one way round. The long leg goes towards the pin, the short leg towards GND. Also check that the resistor and the LED are in the same rows of the breadboard as the wires.

**The button does nothing, or toggles by itself.**
Push buttons on a breadboard should sit across the middle gap. Check that one leg goes to the pin and the leg on the same side, diagonally opposite, goes to GND.

**The servo twitches or the board keeps resetting.**
Motors pull short bursts of current. Power the servo from 5 V (VBUS on the Pico, 5V on the Uno), never from 3.3 V. For bigger servos, use a separate supply and connect its GND to the board's GND.

**The I2C scanner finds nothing.**
Check the four wires first: power, GND, SDA and SCL. SDA and SCL swapped is the most common mistake. Then check that your module works at 3.3 V if you use a Pico.

## How we tested this code

Every MicroPython file in this repository was checked with `mpy-cross`, and the seven starter projects were also run against a simulated board that fakes the pins, the clock, the knob and the sensors, so we could check the logic, the debouncing and the state machine step by step. Every Arduino sketch was compiled for the Arduino Uno with the official Arduino tools. Small differences between boards can still happen. If something behaves differently on yours, send a message to [@entrenology](https://instagram.com/entrenology) on Instagram.

## Want to go further?

These seven projects are the free starting point. The book **Hardware From Scratch** is 30 real projects, step by step, in five levels from beginner to pro: a pedestrian crossing, a thermometer with a screen, a parking sensor, a keypad safe, two robot cars, a plant waterer, a door alarm that notifies your phone, bare-metal C, FreeRTOS, a self-balancing robot, a Raspberry Pi camera that follows movement, your own circuit board and a G-code drawing robot. Every project has the wiring, the complete code, the theory explained in plain English and a troubleshooting list. The code is all in the `book` folder; the explanations are in the book.

👉 [entrenology.gumroad.com](https://entrenology.gumroad.com)

Made by [@entrenology](https://instagram.com/entrenology)
