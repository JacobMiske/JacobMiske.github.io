---
layout: post
title: "Replacing a Potentiometer with PWM and an RC Filter"
date: 2019-08-10 09:00:00 -0400
categories: electronics embedded
description: How we drove a utility cart's speed controller from a Raspberry Pi by turning PWM into the analog voltage its throttle potentiometer used to provide.
---

During a hack week at a summer internship, my team set out to drive a small electric utility cart from a computer.
The first job was finding out how the throttle talked to the motor controller. It turned out to be the simplest
possible interface: a potentiometer whose wiper voltage set the speed. A controller that reads a plain analog
voltage can be driven by anything that produces one, so we replaced the pedal with a Raspberry Pi.

The Pi has no true analog output (DAC), but it does have hardware PWM. A low-pass filter turns PWM into a
steady voltage. This post covers the design.

## Reverse-engineering the throttle

With the cart's drive wheels lifted off the ground, a multimeter on the throttle connector showed three wires:

- a reference supply,
- ground,
- the wiper, which swept smoothly from near 0 V to near the reference as the pedal moved.

A potentiometer throttle is just a voltage divider, so any source that can produce the same voltage range,
referenced to the same ground, looks identical to the controller.

## From PWM to a DC level

A PWM signal switching between 0 and $$V_H$$ with duty cycle $$D$$ has an average value of $$D\,V_H$$. An RC
low-pass filter keeps that average and removes most of the switching:

$$f_c = \frac{1}{2\pi RC}$$

With the PWM frequency well above $$f_c$$, the capacitor charges and discharges almost linearly during each period,
and the remaining peak-to-peak ripple is approximately

$$V_\text{ripple} \approx \frac{V_H\,D(1-D)}{f_\text{PWM}\,RC}$$

which is worst at $$D = 0.5$$, where it equals $$V_H / (4 f_\text{PWM} RC)$$.

For a 3.3 V Pi output at 10 kHz with $$R = 10$$ kΩ and $$C = 1$$ µF:

- $$f_c \approx 16$$ Hz.
- The worst-case ripple is $$3.3 / (4 \times 10^4 \times 10^{-2}) \approx 8$$ mV, well under 1% of full scale.
- The step response settles in about $$5RC = 50$$ ms, which is far quicker than a cart can change speed.

The trade-off is always ripple against response time. A larger $$RC$$ gives a smoother output but a slower one. A
second RC stage, or a higher PWM frequency, reduces ripple without slowing the response as much.

## Matching levels and loading

Two details made the difference between a bench demo and a reliable setup:

1. **Buffer the filter output.** An RC filter with a 10 kΩ resistor has a high output impedance, so any input
   resistance in the controller divides the voltage down and shifts the speed. An op-amp voltage follower after the
   capacitor fixes this.
2. **Scale to the controller's range.** The Pi tops out at 3.3 V, and many throttles run from a 5 V reference. The
   same op amp can be wired as a non-inverting amplifier with gain $$1 + R_f/R_g$$. For example,
   $$R_f = 5$$ kΩ and $$R_g = 10$$ kΩ give a gain of 1.5, scaling 3.3 V to about 5 V. The op amp must be powered
   from the higher rail and should be able to swing close to it.

The Pi's ground also has to be tied to the controller's ground. Without a common reference the "voltage" means
nothing.

## Generating the PWM

Software PWM on a Linux machine jitters whenever the scheduler is busy, and a filtered output would show that
jitter as noise. The Pi's hardware PWM channels (on GPIO 12, 13, 18 and 19) don't have this problem. With the
`pigpio` library it takes a single call:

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

`hardware_PWM` takes its duty cycle in millionths, so `500_000` is 50%.

## Failing safe

If software is going to control a vehicle, decide up front what happens when the software stops. A held PWM
output keeps the last duty cycle, so if the program crashes, the cart keeps going at that speed. Some precautions
worth taking:

- Add a pulldown so the throttle reads zero when the Pi is unpowered or its pin is floating.
- Use a watchdog that sets the throttle to zero if commands stop arriving.
- Keep the cart's own key switch and brake within reach.
- Test with the drive wheels off the ground first.

The same pattern of PWM, RC filter and op-amp buffer works for any device with a voltage control input: lab power
supplies with remote programming, analog setpoints on industrial drives, or bias voltages for sensors.

*Adapted from a shorter note on [my personal blog](https://www.jacobmiske.com/2019/08/hacked-into-speed-controller-for.html).
See also my [embedded notes](/embedded_basics/) on PWM and servos.*
