---
layout: post
title: "Picking a Switch: BJT, MOSFET or Relay"
date: 2020-10-13 09:00:00 -0400
categories: electronics
description: How I choose between a BJT, a MOSFET and a relay to switch a load from a microcontroller pin, with sizing numbers.
---

A lot of my projects come down to the same problem. A 3.3 V or 5 V logic pin needs to turn on something big: a
motor, a valve, a heater, a pump or a strip of LEDs. The pin can't do it alone. A Raspberry Pi pin should stay
under about 16 mA, and a small motor wants hundreds.

So something has to sit between the pin and the load. I usually pick one of three parts: a bipolar transistor
(BJT), a MOSFET or a relay. Here's how I choose, and how I size the parts around each one.

## BJT: cheap and good for small loads

The classic setup is an NPN transistor on the low side. The emitter goes to ground, and the load sits between the
supply and the collector.

To use a BJT as a switch, you drive it hard into saturation. Then the drop across it falls to a few tenths of a
volt. The gain $$\beta$$ on the datasheet is for amplifier use, not switching. For a switch, I plan on a gain of
just 10 to 20:

$$I_B \geq \frac{I_C}{\beta_\text{forced}}, \qquad R_B = \frac{V_\text{pin} - V_{BE}}{I_B}$$

Say the load draws 200 mA from a 3.3 V pin, and I use a gain of 20. Then $$I_B = 10$$ mA and
$$R_B = (3.3 - 0.7)/0.010 = 260\ \Omega$$. A standard 220 Ω resistor works. The transistor burns about
$$0.25 \times 0.2 = 50$$ mW, which a small TO-92 part handles fine.

The catch is that the pin has to feed that base current the whole time it's on. Past a few hundred milliamps,
that gets hard, and the transistor starts to waste real power.

## MOSFET: my default for DC loads

A MOSFET is turned on by voltage, not current. Once its gate is charged, it draws almost nothing. When it's fully
on, it acts like a tiny resistor, $$R_{DS(on)}$$. The power it wastes is

$$P = I^2 R_{DS(on)}$$

A 2 A load through a 30 mΩ MOSFET wastes just 0.12 W. A BJT at that current would waste several times more.

A common mistake is trusting the threshold voltage, $$V_{GS(th)}$$. That's the voltage where the part
*barely* starts to conduct, often at just 250 µA. What you want is the gate voltage where the datasheet lists
$$R_{DS(on)}$$.

Many common power MOSFETs, like the IRF540, only list it at 10 V. From a 3.3 V pin they turn on part way and get
hot. A "logic-level" MOSFET lists $$R_{DS(on)}$$ at 4.5 V or lower. For a 3.3 V board, I look for one rated at
2.5 V. If I can't find one, I add a small driver stage.

I add two resistors too. A small one in series with the gate (around 100 Ω) tames the current spike when the gate
charges. A large one from gate to source (around 100 kΩ) holds the MOSFET off while the board boots and its pins
float.

## Relay: for AC and isolation

A relay is a coil that pulls metal contacts together. It does things a transistor can't:

- The load is fully cut off, electrically, from your logic.
- It switches AC, like a wall outlet, as easily as DC.
- When closed, the contacts drop almost no voltage.

It has costs too. It takes milliseconds to switch. The contacts bounce when they close. They wear out after
something like 100,000 switches at full load. And the coil needs more current than a pin can give: a small 5 V
relay draws 70 to 90 mA.

So a relay still needs a BJT or MOSFET to drive its coil. It also needs a flyback diode across the coil. When the
driver shuts off, the coil tries to keep its current flowing ($$V = L\,di/dt$$). With nowhere to go, that current
makes a spike of tens or hundreds of volts, and the spike kills the transistor. A diode across the coil, with the
cathode toward the supply, gives the current a path. It slows the relay's release a little. If speed matters, put
a Zener in series with the diode.

## What I usually pick

| Load | My pick |
|---|---|
| Under ~200 mA DC: LEDs, buzzers, a relay coil | NPN BJT, or a small logic-level MOSFET |
| ~200 mA to tens of amps DC: motors, heaters, PWM dimming | Logic-level N-channel MOSFET |
| AC from the wall, or anything that needs isolation | Relay, or a solid-state relay |
| Fast PWM, above a few hundred Hz | MOSFET, never a mechanical relay |

One fix to something I wrote years ago: the billions of transistors in a modern chip are not BJTs. Digital chips
are built from CMOS, which uses pairs of MOSFETs, because a MOSFET gate draws almost no current at rest. BJTs still
show up in amplifiers, voltage references and some RF and power parts.

## Try it in SPICE first

You can see the flyback spike in [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html).
This netlist drives a 100 mH, 60 Ω coil, about what a small relay looks like, through a small MOSFET. Run it and
plot `V(n1)`. Then comment out `D1` and run it again.

```
* Relay coil kick, with and without a flyback diode
V1   vcc 0  5
L1   vcc n1 100m Rser=60
D1   n1  vcc 1N4148
M1   n1  g  0 0 2N7002
Vg   g   0  PULSE(0 3.3 1m 10n 10n 10m 20m)
.tran 30m
.end
```

With the diode, the drain sits about one diode drop above 5 V. Without it, the drain shoots up until the MOSFET
breaks down. In a real circuit, that's the moment you smell burnt silicon.

*Based on a shorter note on [my personal blog](https://www.jacobmiske.com/2020/10/electrical-switches-bjts-mosfets-and.html).
For GPIO, PWM and sensor basics, see my [embedded notes](/embedded_basics/).*
