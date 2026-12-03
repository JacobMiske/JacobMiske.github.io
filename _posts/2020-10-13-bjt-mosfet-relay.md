---
layout: post
title: "Picking a Switch: BJT, MOSFET or Relay"
date: 2020-10-13 09:00:00 -0400
categories: electronics
description: A practical guide to switching a load from a microcontroller pin with a BJT, a MOSFET or a relay, with worked sizing numbers.
---

A lot of hobby and lab electronics comes down to one job: a 3.3 V or 5 V logic pin needs to turn on something
that draws far more current than the pin can supply. That might be a motor, a solenoid valve, a heater, an LED strip
or a pump. The three usual choices are a bipolar junction transistor (BJT), a MOSFET or an electromechanical relay.
This post covers how I choose between them and how to size the parts around each one.

A microcontroller GPIO pin can typically source or sink only a few milliamps to a couple of tens of milliamps, so
the switch always sits between the pin and the load. A Raspberry Pi pin, for example, should stay under about
16 mA.

## BJT: cheap and fine for small loads

An NPN transistor on the low side (emitter to ground, load between the supply and the collector) is the classic
small-load switch. To use it as a switch, you drive it into **saturation**, where the collector-emitter voltage
falls to a few tenths of a volt. The datasheet's current gain $$\beta$$ (or $$h_{FE}$$) is a linear-region figure.
For a hard switch, design with a *forced* beta of about 10 to 20:

$$I_B \geq \frac{I_C}{\beta_\text{forced}}, \qquad R_B = \frac{V_\text{pin} - V_{BE}}{I_B}$$

For a 200 mA load from a 3.3 V pin with $$\beta_\text{forced} = 20$$: $$I_B = 10$$ mA and
$$R_B = (3.3 - 0.7)/0.010 = 260\ \Omega$$, so a standard 220 Ω resistor works. The transistor dissipates about
$$V_{CE(sat)} \cdot I_C \approx 0.25 \times 0.2 = 50$$ mW, which a TO-92 package handles easily.

The downside is the base current, which the pin has to supply continuously. Past a few hundred milliamps of load,
that drive current gets awkward and the saturation voltage starts to waste real power.

## MOSFET: the default for DC loads

A MOSFET is controlled by voltage, so once its gate capacitance is charged it draws essentially no steady current.
When it's fully on, it behaves like a small resistor, $$R_{DS(on)}$$, so its conduction loss is

$$P = I^2 R_{DS(on)}$$

A 2 A load through a 30 mΩ MOSFET dissipates only 0.12 W. A BJT at that current would dissipate several times as
much.

The common mistake is reading the gate threshold voltage, $$V_{GS(th)}$$, as the turn-on voltage. It's the voltage
at which the device *barely* begins to conduct, often specified at only 250 µA. What matters is the gate voltage at
which the datasheet specifies $$R_{DS(on)}$$:

- Many classic power MOSFETs (the IRF540 is a well-known example) only specify $$R_{DS(on)}$$ at $$V_{GS} = 10$$ V.
  From a 3.3 V pin they are only partly on and get hot.
- A **logic-level** part specifies $$R_{DS(on)}$$ at 4.5 V or lower. For a 3.3 V microcontroller, look for one rated
  at 2.5 V. If none fits, add a small gate-driver stage.

Two resistors finish the circuit. A series gate resistor (around 100 Ω) limits the charging current spike and damps
ringing. A pulldown from gate to source (around 100 kΩ) keeps the MOSFET off while the microcontroller is booting
and its pins are floating.

## Relay: isolation and AC

A relay is a coil that pulls mechanical contacts together. Its strengths are things a transistor can't do:

- It gives true **galvanic isolation** between the control side and the load.
- It switches **AC** loads, such as mains appliances, as easily as DC.
- When it's closed, the drop across the contacts is very small, with no semiconductor junction in the path.

The costs:

- It's slow, taking milliseconds to operate.
- The contacts bounce when they close.
- It has a finite rated life, often on the order of $$10^5$$ operations at full load.
- The coil needs far more current than a pin can supply: a small 5 V relay draws roughly 70 to 90 mA.

So a relay still needs a BJT or MOSFET to drive its coil. It also needs a **flyback diode** across the coil. When
the driver turns off, the coil's inductance tries to keep current flowing ($$V = L\,di/dt$$), and without a path for
that current the voltage spike can reach tens or hundreds of volts and destroy the transistor. A diode across the
coil (cathode to the supply) clamps the spike. It does slow the contact release a little. If release speed matters,
a diode in series with a Zener lets the coil voltage swing higher and the current decay faster.

## Rules of thumb

| Load | My usual pick |
|---|---|
| Under ~200 mA DC, such as LEDs, small buzzers or a relay coil | NPN BJT, or a small logic-level MOSFET |
| DC loads from ~200 mA to tens of amps, motors, heaters, PWM dimming | Logic-level N-channel MOSFET |
| AC mains, or anything needing isolation from the logic | Relay (or a solid-state relay) |
| Fast switching, such as PWM above a few hundred Hz | MOSFET; never a mechanical relay |

One correction to something I once wrote: the billions of transistors in a modern processor are not BJTs. Digital
logic is built from CMOS, complementary pairs of MOSFETs, because a MOSFET gate draws almost no static current.
BJTs still show up where their analog behavior helps, as in amplifiers, references and some RF and power stages.

## Check it in SPICE first

The flyback spike is easy to see in [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html).
This netlist drives a 100 mH, 60 Ω relay-like coil through a small MOSFET. Run it, plot `V(n1)`, then comment out
`D1` and run it again:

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

With the diode, the drain voltage settles at about one diode drop above 5 V. Without it, the drain spikes until
the MOSFET's body breaks down, and that energy is what destroys parts in a real circuit.

*Adapted from a shorter note on [my personal blog](https://www.jacobmiske.com/2020/10/electrical-switches-bjts-mosfets-and.html).
For GPIO, PWM and sensor basics, see my [embedded notes](/embedded_basics/).*
