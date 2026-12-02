---
layout: page
title: DC and AC Circuits
permalink: /physics_circuits/
description: Ohm's and Kirchhoff's laws, RC transients, phasors and impedance, AC power and three-phase basics with worked examples.
mathjax: true
---

Circuit theory is a lumped approximation of electromagnetism: as long as the circuit is small compared to the
wavelength of the signals in it, voltages and currents can be treated as properties of nodes and branches. See
[Electromagnetism](/physics_em/) for the underlying fields.

### Basic quantities

- Current $$I = dq/dt$$ [A = C/s]. *Conventional* current flows from + to −, opposite to the electrons' motion.
- Voltage $$V$$ [V = J/C]: energy per unit charge between two points.
- Power delivered to an element $$P = V I$$ [W].

### DC circuits

**Ohm's law** for a resistor, and resistance of a uniform conductor:

$$
V = I R, \qquad R = \frac{\rho_e \ell}{A}, \qquad P = I^2 R = \frac{V^2}{R}
$$

- $$R$$: resistance [Ω]; $$\rho_e$$: resistivity [Ω·m] (copper ≈ $$1.68\times10^{-8}$$ Ω·m at 20 °C); $$\ell$$: length [m]; $$A$$: cross-section [m²]

**Kirchhoff's laws:**

- KCL (charge conservation): the currents into any node sum to zero, $$\sum I = 0$$.
- KVL (energy conservation): the voltages around any closed loop sum to zero, $$\sum V = 0$$.

**Series and parallel:**

$$
R_{series} = R_1 + R_2 + \dots, \qquad \frac{1}{R_{parallel}} = \frac{1}{R_1} + \frac{1}{R_2} + \dots
$$

Capacitors combine the opposite way (parallel capacitances add), inductors combine like resistors.

**Voltage divider:** $$V_{out} = V_{in} \, R_2 / (R_1 + R_2)$$, valid only when the load drawn from $$V_{out}$$ is small.

**Thévenin equivalent:** any linear two-terminal network behaves like a single source $$V_{th}$$ in series with
$$R_{th}$$. $$V_{th}$$ is the open-circuit voltage; $$R_{th}$$ is the resistance seen with sources zeroed (voltage
sources shorted, current sources opened). Maximum power transfer to a load occurs when $$R_{load} = R_{th}$$.

### Capacitors, inductors and transients

$$
i_C = C \frac{dv}{dt}, \qquad v_L = L \frac{di}{dt}, \qquad E_C = \tfrac{1}{2} C V^2, \qquad E_L = \tfrac{1}{2} L I^2
$$

- $$C$$: capacitance [F]; $$L$$: inductance [H]; $$E$$: stored energy [J]

A capacitor voltage and an inductor current cannot change instantaneously. For a first-order circuit stepping from an
initial value to a final value:

$$
x(t) = x_{\infty} + \left(x_0 - x_{\infty}\right) e^{-t/\tau}, \qquad \tau_{RC} = R C, \qquad \tau_{RL} = L / R
$$

After one time constant a charging capacitor reaches 63.2% of its final voltage; after $$5\tau$$ it is within 1%.

### AC circuits and phasors

A sinusoid $$v(t) = V_p \cos(\omega t + \phi)$$ with angular frequency $$\omega = 2\pi f$$ [rad/s] is represented by the
complex phasor $$\tilde{V} = V_p e^{j\phi}$$. With phasors, every element obeys an Ohm's law $$\tilde{V} = Z \tilde{I}$$
with complex **impedance** $$Z$$ [Ω]:

$$
Z_R = R, \qquad Z_L = j\omega L, \qquad Z_C = \frac{1}{j\omega C} = -\frac{j}{\omega C}
$$

Here $$j = \sqrt{-1}$$. Impedances combine exactly like resistances. Write $$Z = R + jX$$, where $$X$$ is the
reactance. Inductive reactance $$X_L = \omega L$$ makes current lag voltage; capacitive reactance
$$X_C = 1/(\omega C)$$ makes current lead.

**RMS values.** For a sinusoid, $$V_{rms} = V_p / \sqrt{2}$$. Mains "120 V" is RMS; its peak is 170 V.

**Series resonance.** The reactances cancel when

$$
\omega_0 = \frac{1}{\sqrt{L C}}, \qquad f_0 = \frac{1}{2\pi\sqrt{L C}}
$$

### AC power

With $$\theta$$ the angle by which voltage leads current:

$$
P = V_{rms} I_{rms} \cos\theta \ \text{[W]}, \qquad Q = V_{rms} I_{rms} \sin\theta \ \text{[var]}, \qquad S = V_{rms} I_{rms} \ \text{[VA]}
$$

The **power factor** is $$\text{pf} = \cos\theta = P/S$$. Reactive power $$Q$$ sloshes back and forth between source and
the fields of L and C each cycle without doing net work, but it still costs current, and therefore $$I^2R$$ losses, in
the wires.

### Three-phase power

Three-phase systems use three sinusoids 120° apart. For a balanced load the instantaneous total power is constant,
which is why large generators and motors use it (see [AC Phases](/electricalphase/)). In a wye (Y) connection,

$$
V_{LL} = \sqrt{3}\, V_{ph}, \qquad P = \sqrt{3}\, V_{LL} I_L \cos\theta
$$

- $$V_{LL}$$: line-to-line RMS voltage [V]; $$V_{ph}$$: line-to-neutral RMS voltage [V]; $$I_L$$: line current [A]

### Intuition and common mistakes

- **Capacitor = open circuit at DC, short at high frequency. Inductor = the reverse.** That one rule predicts most filter
  behavior before any math.
- **Do not add AC voltage magnitudes.** The voltages across R, L and C in series add as phasors, so the individual
  magnitudes can exceed the source voltage.
- **Watts vs volt-amperes.** Equipment sizing (wire, breakers, transformers) is set by current and therefore by VA,
  not by real power alone.
- **Know whether a value is peak, peak-to-peak or RMS.** Oscilloscopes show peak; meters and nameplates usually show RMS.
- The 1/(2π) between f [Hz] and ω [rad/s] is a common factor-of-six error.

### Worked examples

**Example 1: Divider and RC timing.** A 12 V source feeds $$R_1 = 10$$ kΩ in series with $$R_2 = 4.7$$ kΩ. What is the
voltage across $$R_2$$? Separately, a 10 kΩ resistor charges a 100 µF capacitor from 0 V: how long until it reaches 90%
of the supply?

$$
V_{out} = 12 \cdot \frac{4.7}{14.7} = 3.84\ \text{V}
$$

$$
\tau = (10^4)(10^{-4}) = 1.0\ \text{s}, \qquad 0.9 = 1 - e^{-t/\tau} \Rightarrow t = \tau \ln 10 = 2.30\ \text{s}
$$

**Example 2: Series RLC on the mains.** $$R = 10$$ Ω, $$L = 50$$ mH and $$C = 100$$ µF are in series across
120 V RMS, 60 Hz. Find the current, power factor, and real and reactive power.

$$
\omega = 377\ \text{rad/s}, \quad X_L = 18.85\ \Omega, \quad X_C = 26.53\ \Omega, \quad Z = 10 - j\,7.68\ \Omega
$$

$$
\lvert Z \rvert = 12.61\ \Omega, \quad \theta = -37.5^\circ, \quad I_{rms} = \frac{120}{12.61} = 9.52\ \text{A}
$$

$$
\text{pf} = \cos(-37.5^\circ) = 0.793\ \text{(leading)}, \quad P = I^2 R = 906\ \text{W}, \quad Q = I^2 X = -696\ \text{var}, \quad S = 1142\ \text{VA}
$$

The circuit is net capacitive below its resonant frequency $$f_0 = 1/(2\pi\sqrt{LC}) = 71.2$$ Hz.

**Example 3: Three-phase motor feed.** A 50 kW load at power factor 0.85 runs on a 480 V (line-to-line) three-phase
supply. Find the line current.

$$
I_L = \frac{P}{\sqrt{3}\, V_{LL}\, \text{pf}} = \frac{50\,000}{\sqrt{3}(480)(0.85)} = 70.8\ \text{A}
$$

The line-to-neutral voltage is $$480/\sqrt{3} = 277$$ V, the familiar voltage for commercial lighting circuits.

### Related pages

- [AC Phases](/electricalphase/)
- [Electromagnetism](/physics_em/)
- [Energy Physics notes](/energyphysics/)

[← Physics contents](/physics_toc/)
