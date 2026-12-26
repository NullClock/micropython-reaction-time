# Micropython Reaction Time

A small, lightweight game written in micropython! To test your reaction time.

### Requirements:
- A microcontroller (tested on Pi Pico, idk about others0
- An I2C 16x2 LCD
- A button
- A fast reaction time, obviously

## Setup

Install Micropython on the Pi Pico. Search up a tutorial on how to do that if you don't know how, and then come back here.

After that, copy this repo or unzip it into your board.

Pinout:
- LCD GND pin → MC GND pin (obvi)
- LCD VDD/VIN/5v pin → MC VSYS, VBUS, or 5V pin(s)
- LCD SDA pin → MC I/O Pin 0
- LCD SCL pin → MC I/O Pin 1
- Button gate 1 → MC GND
- Button gate 2 → MC I/O Pin 5

After wiring it up, upload the code using your favorite IDE, such as Thonny, or my personal favorite, the [browser-based ViperIDE](https://viper-ide.org/), et viola!
