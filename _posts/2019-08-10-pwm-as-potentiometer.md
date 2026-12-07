---
layout: post
title: "Replacing a Potentiometer with PWM and an RC Filter"
date: 2019-08-10 09:00:00 -0400
categories: electronics embedded
description: How we drove a utility cart's speed controller from a Raspberry Pi by turning PWM into the voltage its throttle used to make.
---

My summer internship had a hack week, and my team wanted to drive a small electric utility cart from a computer.
First we had to learn how the throttle talked to the motor controller. It was about as simple as it gets. The
pedal turned a potentiometer, and the voltage on its middle pin set the speed.

If the controller just reads a voltage, anything that makes that voltage can drive it. So we swapped the pedal for
a Raspberry Pi. The Pi has no true analog output, but it does have hardware PWM. Put PWM through a low-pass filter
and you get a steady voltage. Here's how we set it up.

## Probing the throttle

We lifted the drive wheels off the ground first. Then I put a multimeter on the throttle plug and found three
wires: a supply, a ground, and the middle pin (the wiper). The wiper went smoothly from near 0 V up to near the
supply as the pedal moved.

A pot is just a voltage divider. Any source that makes the same range of voltages, on the same ground, looks the
same to the controller.

## Turning PWM into a voltage

A PWM signal flips between 0 and $$V_H$$. If it's high for a fraction $$D$$ of the time (the duty cycle), its
average is $$D\,V_H$$. A resistor and a capacitor make a low-pass filter. It keeps the average and smooths out
most of the switching. Its cutoff is

$$f_c = \frac{1}{2\pi RC}$$

If the PWM runs much faster than $$f_c$$, a little ripple is left over. It's about

$$V_\text{ripple} \approx \frac{V_H\,D(1-D)}{f_\text{PWM}\,RC}$$

The ripple is worst at 50% duty, where it's $$V_H / (4 f_\text{PWM} RC)$$.

We used a 3.3 V Pi output at 10 kHz, with $$R = 10$$ kΩ and $$C = 1$$ µF. That gives:

- a cutoff of about 16 Hz,
- at most about 8 mV of ripple, under 1% of full scale,
- about 50 ms ($$5RC$$) to settle after a change, which is much faster than a cart can speed up.

You're always trading ripple for speed. A bigger $$RC$$ is smoother but slower. A second RC stage, or faster PWM,
cuts the ripple without slowing things down as much.

## Two details that matter

First, buffer the filter. With a 10 kΩ resistor in the filter, the controller's own input pulls the voltage down
and shifts the speed. An op amp wired as a voltage follower, right after the capacitor, stops that.

Second, match the range. The Pi only goes up to 3.3 V, and many throttles use a 5 V supply. The same op amp can add
gain. Wired as a non-inverting amp, its gain is $$1 + R_f/R_g$$. With $$R_f = 5$$ kΩ and $$R_g = 10$$ kΩ the gain
is 1.5, so 3.3 V becomes about 5 V. Power the op amp from the 5 V side, and pick one that can swing close to its
supply.

The Pi's ground also has to connect to the controller's ground. A voltage means nothing without a shared zero.

## Making the PWM

Software PWM on Linux jitters whenever the system gets busy. After the filter, that jitter shows up as noise. The
Pi's hardware PWM pins (GPIO 12, 13, 18 and 19) don't have that problem. With the `pigpio` library it's one call:

```python
import pigpio

pi = pigpio.pi()                    # connects to the pigpiod daemon
THROTTLE_PIN = 18                   # hardware PWM channel
PWM_HZ = 10_000

def set_throttle(fraction):
    """fraction: 0.0 (stopped) to 1.0 (full throttle)."""
    fraction = min(max(fraction, 0.0), 1.0)
    pi.hardware_PWM(THROTTLE_PIN, PWM_HZ, int(fraction * 1_000_000))

set_throttle(0.0)
```

`hardware_PWM` takes the duty cycle in millionths, so `500_000` means 50%.

## Plan for the crash

If code is driving a vehicle, decide what happens when the code stops. The PWM keeps its last setting. If the
program crashes at half speed, the cart keeps going at half speed. A few things help:

- A pulldown resistor, so the throttle reads zero if the Pi loses power or the pin floats.
- A watchdog that sets the throttle to zero if commands stop coming in.
- The cart's own key switch and brake, kept within reach.
- Testing with the wheels off the ground first.

This same trick (PWM, an RC filter and an op amp) works for anything with a voltage control input. That includes
lab power supplies, motor drives and sensor bias lines.

*Based on a shorter note on [my personal blog](https://www.jacobmiske.com/2019/08/hacked-into-speed-controller-for.html).
See also my [embedded notes](/embedded_basics/) on PWM and servos.*
