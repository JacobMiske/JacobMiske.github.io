---
layout: page
title: Embedded and IoT Basics
permalink: /embedded_basics/
description: A practical primer on ESP8266 and Raspberry Pi hardware for engineers, covering GPIO, PWM and servos, I2C and SPI sensors, and getting data off the board with MQTT and HTTP.
---

Small boards are the quickest way to give an experiment sensors, actuators and a network connection. This page covers
the two I reach for most:

- **ESP8266** (NodeMCU, Wemos D1 mini, etc.): a cheap microcontroller with Wi-Fi. No operating system. Programmed in
  C++ through the Arduino toolchain or in MicroPython. Good for a sensor node that runs for months.
- **Raspberry Pi**: a full Linux computer with GPIO pins. Runs ordinary Python, a camera, a web server. Good when you
  need storage, a camera, or heavier processing. It is *not* real-time, so microsecond-accurate timing is hard.

See also my older [RPi car](/rpicar/) notes.

**Contents:** [Electrical ground rules](#electrical-ground-rules) · [GPIO](#gpio-digital-in-and-out) ·
[PWM and servos](#pwm-and-hobby-servos) · [I2C and SPI](#i2c-and-spi-sensors) · [MQTT](#getting-data-off-the-board-mqtt) ·
[HTTP](#http-a-tiny-web-endpoint) · [Pitfalls](#common-pitfalls)

## Electrical ground rules

Read these before wiring anything.

- **Both boards use 3.3 V logic.** Feeding 5 V into a GPIO pin can destroy it. Use a level shifter or a voltage divider
  for 5 V sensors.
- **GPIO pins supply only a few milliamps** (on the order of 10 mA). They can light an LED through a resistor, but
  motors, relays and solenoids need a transistor or driver board.
- **Share a common ground** between the board, the sensors and any external power supply. Without a common
  reference, signals are meaningless.
- **Power servos and motors separately.** A servo stall can draw an amp or more and will brown out the board if it
  shares the board's regulator. Join the grounds, not the positive supplies.
- **Inductive loads need a flyback diode** (relay coils, solenoids, DC motors) to absorb the voltage spike when they
  switch off.

## GPIO: digital in and out

On the Raspberry Pi, the [gpiozero](https://gpiozero.readthedocs.io/) library is the easiest interface. Pin numbers
are Broadcom (BCM) GPIO numbers, not physical header positions.

<!-- notest -->
```python
# Raspberry Pi: LED on GPIO17 (through a 330 ohm resistor), push button on GPIO27 to ground
from gpiozero import LED, Button
from signal import pause

led = LED(17)
button = Button(27, pull_up=True, bounce_time=0.05)   # internal pull-up, 50 ms debounce

button.when_pressed = led.on
button.when_released = led.off
pause()    # keep the script alive, waiting for events
```

The same thing on an ESP8266 in MicroPython. Note that NodeMCU board labels (D1, D2, ...) differ from the GPIO
numbers MicroPython uses: D1 is GPIO5, D2 is GPIO4, D4 is GPIO2 (the on-board LED, active low).

<!-- notest -->
```python
# ESP8266, MicroPython
from machine import Pin
import time

led = Pin(2, Pin.OUT)                 # on-board LED, active low
button = Pin(4, Pin.IN, Pin.PULL_UP)  # D2, button to ground

while True:
    led.value(button.value())         # pressed -> 0 -> LED on (active low)
    time.sleep_ms(10)
```

## PWM and hobby servos

Pulse-width modulation switches a pin on and off quickly; the fraction of time it is on (the duty cycle) sets average
power for LEDs and DC motors. Hobby servos read the *pulse width* instead: at 50 Hz (a 20 ms period), a pulse of
about 1.0 ms means one end of travel, 1.5 ms is center and 2.0 ms is the other end. Many servos accept roughly 0.5 to
2.5 ms; check yours and stay inside its range to avoid grinding against the end stops.

The conversion from angle to duty value is plain arithmetic, worth getting right once:

```python
def servo_duty(angle_deg, *, freq_hz=50, min_us=1000, max_us=2000, resolution=1023, max_angle=180):
    """Duty-cycle register value for a servo angle.

    resolution is the full-scale duty value: 1023 for ESP8266 MicroPython's PWM.duty(),
    65535 for duty_u16().
    """
    angle_deg = max(0.0, min(float(angle_deg), max_angle))      # clamp to the safe range
    pulse_us = min_us + (max_us - min_us) * angle_deg / max_angle
    period_us = 1_000_000 / freq_hz
    return round(pulse_us / period_us * resolution)

for a in (0, 90, 180, 270):
    print(a, servo_duty(a), servo_duty(a, resolution=65535))
# 0 -> 51, 90 -> 77, 180 -> 102; 270 is clamped to 180
```

Using it on an ESP8266:

<!-- notest -->
```python
# ESP8266, MicroPython: servo signal on D5 (GPIO14), servo powered from a separate 5 V supply
from machine import Pin, PWM
import time

servo = PWM(Pin(14), freq=50)
for angle in (0, 90, 180, 90):
    servo.duty(servo_duty(angle))     # servo_duty() from the block above
    time.sleep(1)
servo.deinit()
```

On a Raspberry Pi, gpiozero's `AngularServo` handles the arithmetic for you. Software PWM on the Pi jitters because
Linux isn't real-time; for smooth motion use the `pigpio` pin factory (hardware-timed pulses) or a dedicated
PWM board such as the PCA9685 over I2C.

<!-- notest -->
```python
# Raspberry Pi
from gpiozero import AngularServo
from time import sleep

servo = AngularServo(18, min_angle=-90, max_angle=90,
                     min_pulse_width=1.0e-3, max_pulse_width=2.0e-3)
for angle in (-90, 0, 90, 0):
    servo.angle = angle
    sleep(1)
```

## I2C and SPI sensors

Most digital sensors speak one of two buses:

| | I2C | SPI |
|---|---|---|
| Wires | 2 (SDA data, SCL clock) + ground | 4 (MOSI, MISO, SCK, and one CS per device) + ground |
| Addressing | Each device has a 7-bit address; many devices share the bus | A chip-select line per device |
| Speed | 100 kHz or 400 kHz typical | Several MHz |
| Good for | Temperature, IMU, pressure, ADCs, PWM drivers | Displays, fast ADCs, SD cards |

**I2C needs pull-up resistors** on SDA and SCL (often 4.7 kΩ to 3.3 V). Many breakout boards include them. Always
scan the bus first to confirm wiring and find addresses: `i2cdetect -y 1` on a Pi, or `I2C.scan()` in MicroPython.

Reading a sensor is usually "write a register address, read some bytes, decode them". The decoding step is pure
Python and the place bugs hide, so keep it in its own testable function:

```python
def decode_int16(msb, lsb):
    """Combine two bytes into a signed 16-bit integer (two's complement), big-endian."""
    value = (msb << 8) | lsb
    return value - 0x10000 if value & 0x8000 else value

def raw_to_g(raw, full_scale_g=2.0):
    """Convert a signed 16-bit accelerometer reading to g for a +/-full_scale range."""
    return raw * full_scale_g / 32768

# Bytes as they might come off the bus
samples = [(0x40, 0x00), (0xC0, 0x00), (0xFF, 0xFF), (0x00, 0x00)]
for msb, lsb in samples:
    raw = decode_int16(msb, lsb)
    print(f"0x{msb:02X}{lsb:02X} -> {raw:6d} -> {raw_to_g(raw):+.4f} g")
```

The bus access itself, on a Raspberry Pi with `smbus2` (the addresses and register numbers here are placeholders; take
the real ones from your sensor's datasheet):

<!-- notest -->
```python
from smbus2 import SMBus

ADDR = 0x68          # device address from i2cdetect
REG_DATA = 0x3B      # first data register, from the datasheet

with SMBus(1) as bus:                         # I2C bus 1 on the Pi header
    hi, lo = bus.read_i2c_block_data(ADDR, REG_DATA, 2)
    print(raw_to_g(decode_int16(hi, lo)))
```

And on an ESP8266 in MicroPython:

<!-- notest -->
```python
from machine import Pin, I2C

i2c = I2C(scl=Pin(5), sda=Pin(4), freq=400_000)   # D1 = SCL, D2 = SDA
print([hex(a) for a in i2c.scan()])
hi, lo = i2c.readfrom_mem(0x68, 0x3B, 2)
```

## Getting data off the board: MQTT

[MQTT](https://mqtt.org/) is a lightweight publish/subscribe protocol that suits sensor networks well. Devices
*publish* messages to named *topics* (`lab/rig1/temperature`) on a *broker* (e.g. Mosquitto running on a Pi or a
laptop), and anything interested *subscribes* to those topics. Devices never talk to each other directly, so
adding a logger or a dashboard doesn't require changing the sensor code.

Send JSON with a timestamp and units, so the data still makes sense without the code that produced it:

```python
import json
import time

def make_payload(sensor_id, value, unit):
    return json.dumps({"sensor": sensor_id, "t": time.time(), "value": value, "unit": unit})

msg = make_payload("rig1-tc0", 23.7, "degC")
print(msg)
print(json.loads(msg)["value"])
```

Publishing from a Raspberry Pi with `paho-mqtt` (version 2 API):

<!-- notest -->
```python
import time
import paho.mqtt.client as mqtt

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="rig1-pi")
client.connect("broker.local", 1883, keepalive=60)
client.loop_start()                         # network handling in a background thread

try:
    while True:
        payload = make_payload("rig1-tc0", read_temperature(), "degC")  # your sensor read
        client.publish("lab/rig1/temperature", payload, qos=1)
        time.sleep(5)
finally:
    client.loop_stop()
    client.disconnect()
```

On the ESP8266, MicroPython's `umqtt.simple` module does the same with `MQTTClient(...).connect()` and `.publish()`.
To watch messages from a terminal: `mosquitto_sub -h broker.local -t 'lab/#' -v`.

## HTTP: a tiny web endpoint

Sometimes the simplest interface is a web page you can open on a phone. On a Raspberry Pi, Python's standard library
is enough for a JSON status endpoint:

<!-- notest -->
```python
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class Status(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"temperature_C": 23.7, "ok": True}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("0.0.0.0", 8000), Status).serve_forever()   # then open http://<pi-address>:8000/
```

For anything bigger (buttons, live plots), a small Flask app is the usual next step. Keep such servers on the lab
network: they have no authentication.

## Common pitfalls

- **5 V into a 3.3 V pin.** The most common way to kill a board. Check every sensor's output voltage.
- **Floating inputs.** An input with nothing connected reads random values. Use a pull-up or pull-down resistor (most
  pins have an internal one you can enable).
- **Button bounce.** Mechanical switches chatter for a few milliseconds. Debounce in software (`bounce_time`) or with an
  RC filter.
- **Servo brownouts.** Random resets when a servo moves almost always mean shared power. Give servos their own supply.
- **Blocking the ESP8266.** Long `while` loops without a yield starve the Wi-Fi stack and trip the watchdog timer, which
  resets the board. Use short sleeps or `yield()` in Arduino code.
- **ESP8266 boot pins.** GPIO0, GPIO2 and GPIO15 control the boot mode. Pulling them the wrong way at power-up stops the
  board booting, so avoid them for inputs with external pull resistors.
- **Expecting real-time behavior from a Pi.** Linux can pause your script for milliseconds at any time. Put
  timing-critical loops on a microcontroller and let the Pi supervise.
- **SD card corruption.** Pulling power from a Pi mid-write can corrupt the card. Shut down cleanly
  (`sudo shutdown -h now`), and keep important data off the Pi.

[← Code](/cs/)
