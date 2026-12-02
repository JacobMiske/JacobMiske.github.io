---
layout: page
title: FE Electricity and Magnetism
permalink: /fe_electricity/
description: My FE Mechanical study notes on electrical fundamentals, DC circuit analysis, AC circuits and power factor, three-phase power, transformers, and motors and generators.
mathjax: true
---

My notes on the **Electricity and Magnetism** knowledge area of the FE Mechanical exam. The
July 2020 NCEES specification lists four topics: electrical fundamentals (charge, current,
voltage, resistance, power, energy, magnetic flux), DC circuit analysis (Kirchhoff's laws,
Ohm's law, series and parallel), AC circuit analysis (resistors, capacitors, inductors), and
motors and generators. It is only 5–8 questions, and most of them are short once you know
which relation to use, so this is a good area to bank time. All of the equations are in the free
[NCEES FE Reference Handbook](https://ncees.org/exams/fe-exam/).

* TOC
{:toc}

## Electrical fundamentals

| Quantity | Symbol | SI unit | Relation |
|---|---|---|---|
| Charge | q | coulomb, C | 1 C = 1 A·s |
| Current | I or i | ampere, A | rate of charge flow, i = dq/dt |
| Voltage | V or v | volt, V | energy per unit charge, 1 V = 1 J/C |
| Resistance | R | ohm, Ω | 1 Ω = 1 V/A |
| Power | P | watt, W | 1 W = 1 J/s = 1 V·A |
| Energy | W or E | joule, J | 1 kWh = 3.6 MJ |
| Magnetic flux | Φ | weber, Wb | 1 Wb = 1 V·s |
| Flux density | B | tesla, T | 1 T = 1 Wb/m² |

Ohm's law and power in a resistor:

$$ V = I R, \qquad P = V I = I^2 R = \frac{V^2}{R} $$

Resistance of a uniform conductor:

$$ R = \frac{\rho L}{A}, \qquad R_T = R_0\left[1 + \alpha (T - T_0)\right] $$

- $$\rho$$ = resistivity, Ω·m (copper is about $$1.7\times10^{-8}$$ Ω·m)
- $$L$$ = length, m; $$A$$ = cross-sectional area, m²
- $$\alpha$$ = temperature coefficient of resistance, 1/°C

Energy is power times time: $$W = P\,t$$. Charge passed by a constant current is $$q = I\,t$$.

### Magnetism

A few relations cover nearly everything in this area that is not a circuit:

$$ \Phi = B A \cos\theta, \qquad v = -N\frac{d\Phi}{dt}, \qquad F = B I L \sin\theta $$

- **Faraday's law:** a changing flux linkage induces a voltage in an N-turn coil. The minus sign
  (Lenz's law) says the induced current opposes the change.
- **Force on a conductor:** a wire of length $$L$$ carrying current $$I$$ in a field $$B$$ feels a
  force perpendicular to both. This is the motor principle.
- **Motional emf:** a conductor moving at speed $$u$$ across a field generates $$v = B L u$$. This is
  the generator principle.
- Field around a long straight wire: $$B = \mu_0 I / (2\pi r)$$, with $$\mu_0 = 4\pi\times10^{-7}$$ H/m.

Electric force between point charges (Coulomb's law) is $$F = q_1 q_2 / (4\pi\varepsilon_0 r^2)$$,
with $$\varepsilon_0 = 8.85\times10^{-12}$$ F/m.

## DC circuit analysis

### Series and parallel

$$ R_{series} = R_1 + R_2 + \cdots, \qquad \frac{1}{R_{parallel}} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots $$

Two resistors in parallel: $$R_1 \parallel R_2 = R_1 R_2/(R_1 + R_2)$$. Series elements share the same
current; parallel elements share the same voltage.

**Voltage divider** (two resistors in series across $$V_s$$) and **current divider** (two resistors
in parallel fed by $$I_s$$):

$$ V_1 = V_s \frac{R_1}{R_1 + R_2}, \qquad I_1 = I_s \frac{R_2}{R_1 + R_2} $$

Note the current divider uses the *other* branch's resistance in the numerator: more current
takes the lower-resistance path.

Capacitors combine the opposite way to resistors (parallel capacitances add, series ones
combine as reciprocals). Inductors combine like resistors.

### Kirchhoff's laws

- **KCL:** the sum of currents leaving any node is zero (charge is conserved).
- **KVL:** the sum of voltage rises and drops around any closed loop is zero (energy is conserved).

**Nodal analysis:** pick a ground node, label the unknown node voltages, write KCL at each
non-ground node with every branch current expressed as $$(V_a - V_b)/R$$, and solve. One equation
per unknown node voltage.

**Mesh analysis:** assign a clockwise current to each window of a planar circuit, write KVL around
each mesh (a resistor shared by two meshes carries the difference of the two mesh currents), and
solve. One equation per mesh.

**Thévenin and Norton equivalents:** any linear two-terminal network looks like a source
$$V_{th}$$ in series with $$R_{th}$$, or a source $$I_N = V_{th}/R_{th}$$ in parallel with $$R_{th}$$. Find
$$V_{th}$$ as the open-circuit voltage and $$R_{th}$$ by turning off independent sources (voltage
sources shorted, current sources opened). Maximum power reaches a load when $$R_L = R_{th}$$.

### Capacitors and inductors

$$ i = C\frac{dv}{dt}, \qquad W_C = \tfrac{1}{2} C V^2 $$

$$ v = L\frac{di}{dt}, \qquad W_L = \tfrac{1}{2} L I^2 $$

- $$C$$ = capacitance, farad (F = C/V). Parallel-plate: $$C = \varepsilon A/d$$.
- $$L$$ = inductance, henry (H = V·s/A).
- In DC steady state a capacitor is an **open circuit** and an inductor is a **short circuit**.
- A capacitor's voltage and an inductor's current cannot change instantaneously.

**First-order transients.** Every RC or RL circuit driven by a DC source moves exponentially
from its initial value to its final value:

$$ x(t) = x(\infty) + \left[x(0) - x(\infty)\right] e^{-t/\tau}, \qquad \tau_{RC} = R C, \qquad \tau_{RL} = \frac{L}{R} $$

Here $$x$$ is the capacitor voltage or the inductor current, and $$R$$ is the Thévenin resistance seen
by the C or L. After one time constant the response has covered 63.2% of the change; after five
it is within 1%.

## AC circuit analysis

### Sinusoids and RMS

$$ v(t) = V_m \cos(\omega t + \theta), \qquad \omega = 2\pi f $$

For a sinusoid the effective (RMS) value is $$V_{rms} = V_m/\sqrt{2}$$. Utility voltages and meter
readings are RMS unless stated otherwise: 120 V household service has a peak of about 170 V.
For a symmetric square wave $$V_{rms} = V_m$$; for a triangle wave $$V_{rms} = V_m/\sqrt{3}$$.

### Phasors and impedance

A phasor packs magnitude and phase into one complex number, $$\mathbf{V} = V\angle\theta$$. Ohm's law
then becomes $$\mathbf{V} = \mathbf{I}\,\mathbf{Z}$$, and series/parallel rules, dividers, KVL and KCL all
work exactly as in DC with complex arithmetic.

$$ \mathbf{Z}_R = R, \qquad \mathbf{Z}_L = j\omega L = jX_L, \qquad \mathbf{Z}_C = \frac{1}{j\omega C} = -jX_C $$

- $$\mathbf{Z} = R + jX$$; $$\lvert\mathbf{Z}\rvert = \sqrt{R^2 + X^2}$$, angle $$\theta = \tan^{-1}(X/R)$$, units Ω.
- Inductor: current **lags** voltage by 90°. Capacitor: current **leads** voltage by 90°.
- Admittance $$\mathbf{Y} = 1/\mathbf{Z}$$ (siemens) is handy for parallel branches, since admittances add.
- **Resonance** in a series or parallel RLC circuit occurs when $$X_L = X_C$$, so $$\omega_0 = 1/\sqrt{LC}$$.
  A series RLC circuit has its minimum impedance ($$Z = R$$) at resonance.

### AC power

With RMS phasors and $$\theta = \theta_v - \theta_i$$ (the impedance angle):

$$ \mathbf{S} = \mathbf{V}\,\mathbf{I}^* = P + jQ $$

$$ P = V I \cos\theta, \qquad Q = V I \sin\theta, \qquad \lvert\mathbf{S}\rvert = V I = \sqrt{P^2 + Q^2} $$

| Quantity | Unit | Meaning |
|---|---|---|
| Real power P | W | average power actually converted to work or heat |
| Reactive power Q | var | energy sloshing back and forth in L and C |
| Apparent power S | VA | product of RMS voltage and current; sizes wires and transformers |
| Power factor pf | — | P/S = cos θ |

Sign convention: an **inductive** load has $$\theta > 0$$, absorbs positive Q, and has a **lagging**
power factor (current lags voltage). A **capacitive** load has $$\theta < 0$$, negative Q, and a
**leading** power factor. Most industrial loads (motors) are inductive.

**Power factor correction.** A capacitor in parallel with the load supplies reactive power
locally, so the source sees less current for the same real power. P is unchanged:

$$ Q_C = P\left(\tan\theta_{old} - \tan\theta_{new}\right), \qquad C = \frac{Q_C}{\omega V_{rms}^2} $$

### Three-phase systems

A balanced three-phase source has three equal voltages 120° apart. For a balanced load:

| Connection | Voltage | Current |
|---|---|---|
| Wye (Y) | V_line = √3 · V_phase | I_line = I_phase |
| Delta (Δ) | V_line = V_phase | I_line = √3 · I_phase |

Total power is the same expression in either case, written in line quantities:

$$ P = \sqrt{3}\, V_L I_L \cos\theta, \qquad Q = \sqrt{3}\, V_L I_L \sin\theta, \qquad S = \sqrt{3}\, V_L I_L $$

Equivalently $$P = 3 V_\phi I_\phi \cos\theta$$ per-phase times three. Here $$\theta$$ is the angle of the
per-phase load impedance, not the 30° shift between line and phase voltages. A balanced delta
load of impedance $$Z_\Delta$$ is equivalent to a wye load of $$Z_Y = Z_\Delta/3$$.

### Transformers

An ideal transformer with turns ratio $$a = N_1/N_2$$ (primary to secondary):

$$ \frac{V_1}{V_2} = \frac{N_1}{N_2} = a, \qquad \frac{I_1}{I_2} = \frac{1}{a}, \qquad Z_{1} = a^2 Z_{2} $$

Power in equals power out ($$V_1 I_1 = V_2 I_2$$). Transformers are rated in kVA, and they only work
with AC, since the induced voltage needs a changing flux.

## Motors and generators

Both are energy converters built on the force-on-a-conductor and motional-emf relations above.
The same machine can usually run either way.

**Mechanical power and torque** (the link to every other part of the exam):

$$ P = T\omega, \qquad \omega = \frac{2\pi n}{60}\ \ (n \text{ in rpm}), \qquad \eta = \frac{P_{out}}{P_{in}} $$

For a motor, $$P_{out}$$ is shaft power and $$P_{in}$$ is electrical; for a generator it is the reverse.
Nameplate horsepower is output: 1 hp = 745.7 W.

### DC machines

The armature generates a back emf proportional to flux and speed, $$E_a = K\Phi\omega$$, and
produces torque $$T = K\Phi I_a$$. For a motor:

$$ V_t = E_a + I_a R_a, \qquad P_{dev} = E_a I_a = T\omega $$

For a generator the armature drop subtracts instead: $$V_t = E_a - I_a R_a$$. In a separately
excited or shunt motor, speed is roughly constant with load and controllable by armature voltage;
a series motor has very high starting torque and speeds up dangerously at no load.

### Induction (asynchronous) motors

The stator's rotating field turns at the **synchronous speed**:

$$ n_s = \frac{120 f}{p} $$

- $$n_s$$ in rpm, $$f$$ = supply frequency (Hz), $$p$$ = number of **poles** (not pole pairs).
- At 60 Hz: 2 poles → 3600 rpm, 4 → 1800, 6 → 1200, 8 → 900.

The rotor must turn slower than the field to have induced current, so it runs with **slip**:

$$ s = \frac{n_s - n}{n_s}, \qquad f_{rotor} = s f $$

Slip is typically 2–5% at full load. Input electrical power for a three-phase motor is
$$\sqrt{3} V_L I_L \cos\theta$$, and induction motors always run at a lagging power factor.

### Synchronous machines

A synchronous motor runs at exactly $$n_s$$ regardless of load (zero slip). Its field current can be
adjusted so it runs at a leading power factor, which is one way to correct the power factor of a
plant. Almost all utility generators are synchronous machines; a generator's output frequency
is fixed by its speed and pole count through the same $$n_s = 120 f/p$$.

## Common traps

- Using peak values where RMS is meant. Utility and nameplate voltages and currents are RMS.
- Using pole pairs in $$n_s = 120 f/p$$. The formula wants the total number of poles.
- Leaving speed in rpm in $$P = T\omega$$. Convert to rad/s.
- Confusing lead and lag: inductive load means current lags and the power factor is lagging.
- In power factor correction, forgetting that real power P stays the same; only Q changes.
- Mixing line and phase quantities in three-phase problems, or forgetting the $$\sqrt{3}$$.
- Using motor output (nameplate) power where electrical input is needed. Divide by efficiency.
- Current divider: the numerator is the *opposite* branch resistance.
- Treating a capacitor as a short (or an inductor as an open) in DC steady state. It is the reverse.
- For a transient, using the wrong resistance in $$\tau$$. It is the Thévenin resistance seen by the
  capacitor or inductor.

## Worked examples

### Example 1: Series–parallel circuit

A 24 V battery drives a 4 Ω resistor in series with a parallel pair of 12 Ω and 6 Ω resistors.
Find the battery current, the current in each parallel branch, and the power delivered by the
battery.

<details markdown="1">
<summary>Solution</summary>

$$ R_p = \frac{(12)(6)}{12 + 6} = 4\ \Omega, \qquad R_{total} = 4 + 4 = 8\ \Omega, \qquad I = \frac{24}{8} = 3\ \text{A} $$

The voltage across the parallel pair is $$V_p = (3)(4) = 12$$ V, so

$$ I_{12} = \frac{12}{12} = 1\ \text{A}, \qquad I_{6} = \frac{12}{6} = 2\ \text{A} $$

KCL check: 1 + 2 = 3 A. The current divider gives the same answer: $$I_{6} = 3 \cdot 12/(12 + 6) = 2$$ A.

$$ P = V I = (24)(3) = 72\ \text{W} $$

(36 W in the 4 Ω resistor, 12 W in the 12 Ω and 24 W in the 6 Ω.)

</details>

### Example 2: Charging a capacitor

A discharged 100 µF capacitor is connected through a 10 kΩ resistor to a 12 V DC supply at
t = 0. How long does it take the capacitor voltage to reach 9 V, and how much energy is stored
when it is fully charged?

<details markdown="1">
<summary>Solution</summary>

$$ \tau = R C = (10{,}000)(100\times10^{-6}) = 1.0\ \text{s} $$

$$ v_C(t) = 12\left(1 - e^{-t/\tau}\right) = 9 \;\Rightarrow\; e^{-t/\tau} = 0.25 \;\Rightarrow\; t = \tau \ln 4 = 1.39\ \text{s} $$

$$ W = \tfrac{1}{2} C V^2 = \tfrac{1}{2}(100\times10^{-6})(12)^2 = 7.2\ \text{mJ} $$

</details>

### Example 3: Single-phase load and power factor correction

A 240 V (RMS), 60 Hz supply feeds a load with impedance $$\mathbf{Z} = 8 + j6$$ Ω. Find the current, the
real, reactive and apparent power, and the power factor. Then find the parallel capacitance
that raises the power factor to 0.95 lagging, and the new supply current.

<details markdown="1">
<summary>Solution</summary>

$$ \lvert\mathbf{Z}\rvert = \sqrt{8^2 + 6^2} = 10\ \Omega, \qquad I = \frac{240}{10} = 24\ \text{A} $$

$$ P = I^2 R = (24)^2(8) = 4608\ \text{W}, \qquad Q = I^2 X = (24)^2(6) = 3456\ \text{var} $$

$$ S = V I = (240)(24) = 5760\ \text{VA}, \qquad pf = \frac{P}{S} = 0.80\ \text{lagging} $$

(Lagging because the reactance is inductive.) At 0.95 lagging with the same P:

$$ Q_{new} = P \tan(\cos^{-1} 0.95) = (4608)(0.3287) = 1515\ \text{var} $$

$$ Q_C = 3456 - 1515 = 1941\ \text{var}, \qquad C = \frac{Q_C}{\omega V^2} = \frac{1941}{(2\pi \cdot 60)(240)^2} = 89.4\ \mu\text{F} $$

$$ S_{new} = \sqrt{4608^2 + 1515^2} = 4851\ \text{VA}, \qquad I_{new} = \frac{4851}{240} = 20.2\ \text{A} $$

The supply current drops from 24 A to 20.2 A while delivering the same real power.

</details>

### Example 4: Three-phase induction motor

A 4-pole, 60 Hz, 460 V three-phase induction motor delivers 15 kW at its shaft while running at
1755 rpm. At this load its efficiency is 90% and its power factor is 0.85 lagging. Find the slip,
the shaft torque, the electrical input power and the line current.

<details markdown="1">
<summary>Solution</summary>

$$ n_s = \frac{120 f}{p} = \frac{(120)(60)}{4} = 1800\ \text{rpm}, \qquad s = \frac{1800 - 1755}{1800} = 0.025 = 2.5\% $$

$$ \omega = \frac{2\pi (1755)}{60} = 183.8\ \text{rad/s}, \qquad T = \frac{P_{out}}{\omega} = \frac{15{,}000}{183.8} = 81.6\ \text{N·m} $$

$$ P_{in} = \frac{P_{out}}{\eta} = \frac{15{,}000}{0.90} = 16.67\ \text{kW} $$

$$ I_L = \frac{P_{in}}{\sqrt{3}\, V_L \cos\theta} = \frac{16{,}667}{\sqrt{3}(460)(0.85)} = 24.6\ \text{A} $$

The 1.67 kW difference between input and output is lost as heat in the windings, core,
bearings and fan.

</details>

### Example 5: Step-down transformer

An ideal single-phase 75 kVA transformer is rated 4160 V primary, 480 V secondary. A 3.2 Ω
resistive load is connected to the secondary. Find the turns ratio, the secondary and primary
currents, and the load resistance as seen from the primary. Is the transformer within its rating?

<details markdown="1">
<summary>Solution</summary>

$$ a = \frac{N_1}{N_2} = \frac{4160}{480} = 8.67 $$

$$ I_2 = \frac{480}{3.2} = 150\ \text{A}, \qquad I_1 = \frac{I_2}{a} = \frac{150}{8.67} = 17.3\ \text{A} $$

$$ R_1 = a^2 R_2 = (8.67)^2(3.2) = 240\ \Omega $$

Check: $$4160/240 = 17.3$$ A, matching $$I_1$$. The load draws $$(480)(150) = 72$$ kVA, just under the 75 kVA
rating (rated secondary current is $$75{,}000/480 = 156$$ A), so it is within its rating.

</details>

---

[← FE Resources](/fe_toc/)
