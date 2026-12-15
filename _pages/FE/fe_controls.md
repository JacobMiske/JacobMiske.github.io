---
layout: page
title: FE Measurements, Instrumentation and Controls
permalink: /fe_controls/
description: My FE Mechanical study notes on measurement error and uncertainty, common sensors, strain gauge bridges, data acquisition, first- and second-order response, block diagrams, steady-state error and PID control.
mathjax: true
---

My notes on the **Measurements, Instrumentation, and Controls** knowledge area (about 5–8 questions). It splits
into three parts:

- **measurement**: error, uncertainty and sensors;
- **dynamic response**: how fast a sensor or system reacts;
- **feedback control**: block diagrams, transfer functions, steady-state error and PID.

The questions are usually short. If you know the first-order step response, the second-order formulas and the
closed-loop transfer function, you can answer most of them in under three minutes.

* TOC
{:toc}

## Measurement basics

- **Accuracy:** how close a reading is to the true value.
- **Precision (repeatability):** how close repeated readings are to each other. A gauge can be precise and still
  inaccurate if it's offset.
- **Resolution:** the smallest change the instrument can show.
- **Sensitivity:** output change per unit input change, such as mV per °C.
- **Systematic (bias) error:** the same offset every time. Calibration removes it. Averaging doesn't.
- **Random error:** scatter from reading to reading. Averaging more readings reduces it.

**Statistics of repeated readings.** For $$n$$ readings with mean $$\bar{x}$$ and sample standard deviation
$$s$$, the uncertainty of the *mean* shrinks as more readings are taken:

$$ s_{\bar{x}} = \frac{s}{\sqrt{n}}, \qquad \bar{x} \pm t\, \frac{s}{\sqrt{n}} $$

Here $$t$$ is the Student's t value for your confidence level and $$n - 1$$ degrees of freedom. It's about 2 for
95% confidence once $$n$$ is large.

### Propagation of uncertainty

If a result $$R$$ is calculated from measured inputs $$x_1, x_2, \ldots$$ with independent uncertainties
$$w_1, w_2, \ldots$$, combine them by root-sum-square (the Kline–McClintock method):

$$ w_R = \sqrt{\left(\frac{\partial R}{\partial x_1} w_1\right)^2 + \left(\frac{\partial R}{\partial x_2} w_2\right)^2 + \cdots} $$

A shortcut for products and powers: if $$R = x_1^a x_2^b$$, then the *relative* uncertainties combine as

$$ \frac{w_R}{R} = \sqrt{\left(a \frac{w_1}{x_1}\right)^2 + \left(b \frac{w_2}{x_2}\right)^2} $$

The input with the largest term dominates. Improve that measurement first.

## Sensors

### Temperature

| Sensor | How it works | Strengths | Watch out for |
|---|---|---|---|
| Thermocouple | Two different metals make a small voltage that depends on temperature (Seebeck effect) | Cheap, rugged, wide range (Type K: about −200 to 1250 °C) | Small signal (about 40 µV/°C for Type K); needs a reference (cold) junction correction |
| RTD | Metal resistance rises with temperature | Accurate, stable, nearly linear | Slower; self-heating from the excitation current |
| Thermistor | Ceramic resistance changes a lot with temperature (usually falls: NTC) | Very sensitive | Very nonlinear; narrow range |

For a platinum RTD, a linear model is usually good enough on the exam:

$$ R_T = R_0\,[1 + \alpha (T - T_0)] $$

A Pt100 has $$R_0 = 100\ \Omega$$ at 0 °C and $$\alpha = 0.00385$$ per °C.

### Strain gauges and the Wheatstone bridge

A strain gauge is a thin foil resistor glued to a part. When the part stretches, the gauge's resistance changes:

$$ GF = \frac{\Delta R / R}{\varepsilon} $$

The gauge factor $$GF$$ is about 2 for metal foil gauges. The resistance change is tiny, so it's measured with a
**Wheatstone bridge**: four resistors with an excitation voltage $$V_{ex}$$ across one diagonal and the output read
across the other. With all four arms equal at rest, the output for small strains is

$$ V_{out} \approx \frac{V_{ex}\, GF\, \varepsilon}{4} \times N $$

where $$N$$ is the number of active gauges: 1 for a quarter bridge, 2 for a half bridge, 4 for a full bridge.
(This assumes each extra gauge is placed so its signal adds, such as one gauge in tension and one in compression on
opposite arms.) A dummy gauge on an unstrained piece of the same material, in an adjacent arm, cancels out
temperature effects.

### Other common sensors

- **Displacement:**
  - **LVDT:** a transformer with a moving core; no contact, very fine resolution.
  - **Potentiometer:** a sliding contact on a resistor.
  - **Capacitive and laser sensors.**
- **Force and pressure:**
  - **Load cells:** strain gauges on a flexure.
  - **Piezoelectric sensors:** good for fast, changing loads, but they can't hold a steady (DC) reading.
  - **Pressure transducers:** a diaphragm plus a strain gauge or capacitive sensor.
  - **Manometers:** $$\Delta p = \rho g h$$.
- **Flow:** orifice plates, venturis and pitot tubes, all of which use Bernoulli (see
  [Fluid Mechanics](/fe_fluids/)), plus turbine, magnetic, ultrasonic and Coriolis meters.
- **Motion:** accelerometers (piezoelectric or MEMS), encoders (incremental or absolute) and tachometers.

### Data acquisition

- **Sampling:** to capture a signal, sample faster than twice its highest frequency (the **Nyquist** rule):
  $$f_s > 2 f_{max}$$. Sampling too slowly causes **aliasing**, where a fast signal shows up as a false slow one.
  A signal at $$f$$ sampled at $$f_s$$ appears at $$\lvert f - n f_s \rvert$$ for the whole number $$n$$ that brings
  it below $$f_s/2$$.
- **Anti-aliasing filter:** a low-pass filter before the analog-to-digital converter (ADC) removes content above
  $$f_s/2$$.
- **ADC resolution:** an $$n$$-bit converter over a range $$V_{FS}$$ resolves $$V_{FS}/2^n$$. The quantization
  error is half of that.

## Dynamic response

### First-order systems

Thermometers, RC circuits and tanks draining through a valve behave like this:

$$ \tau \frac{dy}{dt} + y = K\,u(t) $$

For a step input of size $$A$$ starting from $$y_0$$:

$$ y(t) = y_0 + K A\left(1 - e^{-t/\tau}\right) $$

| Time | Fraction of final change |
|---|---|
| 1τ | 63.2% |
| 2τ | 86.5% |
| 3τ | 95.0% |
| 4τ | 98.2% |
| 5τ | 99.3% |

For a thermocouple bead, the lumped-capacitance time constant is $$\tau = \rho c V / (h A_s)$$. A smaller bead or
faster flow gives a quicker sensor.

### Second-order systems

Mass–spring–damper systems, many sensors (accelerometers, pressure transducers) and lots of closed loops look like
this:

$$ \frac{Y(s)}{U(s)} = \frac{K \omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2} $$

- $$\omega_n$$ is the natural frequency and $$\zeta$$ is the damping ratio.
- $$\zeta < 1$$ is underdamped (it overshoots and rings), $$\zeta = 1$$ is critically damped, and $$\zeta > 1$$ is
  overdamped.

For an underdamped step response:

$$ \omega_d = \omega_n\sqrt{1-\zeta^2}, \qquad t_p = \frac{\pi}{\omega_d}, \qquad \%OS = 100\, e^{-\zeta\pi/\sqrt{1-\zeta^2}} $$

$$ t_s \approx \frac{4}{\zeta\omega_n} \quad (2\%\ \text{band}) $$

Sensors are often designed with $$\zeta \approx 0.6$$ to 0.7, which gives a fast response with little overshoot.

## Transfer functions and block diagrams

A transfer function $$G(s)$$ is the Laplace transform of the output over the input, with zero initial conditions.

**Block diagram algebra:**
- Blocks in series multiply: $$G_1 G_2$$.
- Blocks in parallel add: $$G_1 + G_2$$.
- A negative feedback loop with forward path $$G$$ and feedback path $$H$$ gives

$$ T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)} $$

For unity feedback, $$H = 1$$. The **characteristic equation** is $$1 + G(s)H(s) = 0$$. Its roots are the
closed-loop poles.

**Stability:** a linear system is stable if every closed-loop pole has a negative real part (all poles in the left
half of the s-plane). For a polynomial with all positive coefficients, the **Routh–Hurwitz** table tells you
how many roots sit in the right half without solving for them. For a quadratic or cubic, a quick check:

- $$s^2 + a_1 s + a_0$$ is stable if $$a_1, a_0 > 0$$.
- $$s^3 + a_2 s^2 + a_1 s + a_0$$ is stable if all coefficients are positive *and* $$a_2 a_1 > a_0$$.

**Frequency response:** on a Bode plot, the **gain margin** is how much you could raise the gain before the loop
goes unstable (read where the phase is −180°). The **phase margin** is how much extra lag the loop could take
(read where the gain is 0 dB). More margin means a calmer, less oscillatory response.

### Steady-state error

The final value theorem gives the long-term value of a signal without inverting the transform:

$$ \lim_{t\to\infty} f(t) = \lim_{s\to 0} s F(s) $$

(It only works if the system settles, so check stability first.)

For a **unity-feedback** loop, the steady-state error depends on the input and the **system type**, which is the
number of pure integrators ($$1/s$$ factors) in $$G(s)$$:

| Input | Error constant | Type 0 | Type 1 | Type 2 |
|---|---|---|---|---|
| Step | $$K_p = \lim_{s\to0} G(s)$$ | $$1/(1+K_p)$$ | 0 | 0 |
| Ramp | $$K_v = \lim_{s\to0} sG(s)$$ | ∞ | $$1/K_v$$ | 0 |
| Parabola | $$K_a = \lim_{s\to0} s^2G(s)$$ | ∞ | ∞ | $$1/K_a$$ |

(These are for unit inputs. Scale the error by the input size.)

## PID control

The controller output $$u$$ is built from the error $$e = r - y$$:

$$ u(t) = K_p e + K_i \int_0^t e\, dt + K_d \frac{de}{dt}, \qquad G_c(s) = K_p + \frac{K_i}{s} + K_d s $$

| Term | Main effect | Side effect |
|---|---|---|
| Proportional (P) | Faster response; smaller steady-state error | Too much gain causes overshoot and oscillation; error never quite reaches zero for a type 0 plant |
| Integral (I) | Removes steady-state error (adds a $$1/s$$, raising the system type) | Slower and more overshoot; "windup" when the actuator saturates |
| Derivative (D) | Adds damping; less overshoot | Amplifies sensor noise, so it's usually filtered |

**On–off (bang-bang) control** is used in thermostats and other simple loops. A **hysteresis band** (deadband)
keeps the switch from chattering on and off.

**Open loop vs. closed loop:** open loop is simple and cheap, but it can't correct for disturbances. Closed loop
measures the output and corrects, but it needs a sensor and can go unstable if tuned badly.

## Common traps

- Mixing up accuracy and precision. Averaging fixes random error, not bias.
- Adding uncertainties directly instead of root-sum-square (unless the question says "worst case").
- Forgetting the 1/4 factor (or the number of active arms) in bridge output.
- Using 2τ or 3τ when the question asks for 63.2%. That's exactly one time constant.
- Writing the closed-loop transfer function as $$G/(1 - GH)$$ for negative feedback. It's $$1 + GH$$.
- Using the final value theorem on an unstable system.
- Forgetting that a type 1 system already has zero step error, so adding integral action isn't what fixes it.

## Worked examples

All numbers are made up for practice.

### Example 1: Thermocouple lag

A thermocouple with τ = 2.0 s sits in 20 °C air and is plunged into a 100 °C bath. What does it read after 3 s?
How long until it reads within 1 °C of the bath?

<details markdown="1">
<summary>Solution</summary>

$$ T(3) = 20 + 80\left(1 - e^{-3/2}\right) = 20 + 80(0.777) = 82.1\ ^\circ\text{C} $$

Within 1 °C means 79 of the 80 degrees, so $$e^{-t/2} = 1/80$$:

$$ t = 2 \ln 80 = 8.8\ \text{s} $$

</details>

### Example 2: Strain gauge bridge

A quarter bridge with a gauge factor of 2.1 is excited at 5.0 V. The part is strained to 500 µε. What is the bridge
output? What if it's a full bridge with four active gauges?

<details markdown="1">
<summary>Solution</summary>

$$ V_{out} = \frac{(5.0)(2.1)(500\times10^{-6})}{4} = 1.31\ \text{mV} $$

A full bridge with four active arms gives four times as much, 5.25 mV. That's one reason load cells use full
bridges.

</details>

### Example 3: Closed-loop step response

A plant $$G(s) = \dfrac{10}{s(s+2)}$$ has unity negative feedback. Find $$\omega_n$$, $$\zeta$$, the percent
overshoot, the 2% settling time and the steady-state error to a unit step.

<details markdown="1">
<summary>Solution</summary>

$$ T(s) = \frac{G}{1+G} = \frac{10}{s^2 + 2s + 10} $$

Match to $$\omega_n^2 = 10$$ and $$2\zeta\omega_n = 2$$:

$$ \omega_n = 3.16\ \text{rad/s}, \qquad \zeta = \frac{2}{2(3.16)} = 0.316 $$

$$ \%OS = 100\, e^{-0.316\pi/\sqrt{1-0.1}} = 35\%, \qquad t_s = \frac{4}{(0.316)(3.16)} = 4.0\ \text{s} $$

$$G(s)$$ has one integrator (type 1), so the step error is **zero**.

</details>

### Example 4: Steady-state error, type 0

A plant $$G(s) = \dfrac{20}{(s+1)(s+4)}$$ has unity feedback. What is the steady-state error to a unit step? What
simple change would remove it?

<details markdown="1">
<summary>Solution</summary>

$$ K_p = \lim_{s\to0} G(s) = \frac{20}{(1)(4)} = 5, \qquad e_{ss} = \frac{1}{1+K_p} = \frac{1}{6} = 0.167 $$

The output settles about 17% short of the setpoint. Adding integral action (a PI controller) makes the loop type
1 and drives the step error to zero.

</details>

### Example 5: Propagating uncertainty

A heater's power is found from $$P = V^2/R$$ with $$V = 12.0 \pm 0.1$$ V and $$R = 4.00 \pm 0.05\ \Omega$$. Find
$$P$$ and its uncertainty.

<details markdown="1">
<summary>Solution</summary>

$$ P = \frac{12.0^2}{4.00} = 36.0\ \text{W} $$

$$ \frac{\partial P}{\partial V} w_V = \frac{2V}{R}(0.1) = 0.60\ \text{W}, \qquad \frac{\partial P}{\partial R} w_R = \frac{V^2}{R^2}(0.05) = 0.45\ \text{W} $$

$$ w_P = \sqrt{0.60^2 + 0.45^2} = 0.75\ \text{W} $$

So $$P = 36.0 \pm 0.75$$ W, about ±2.1%. The voltage term is bigger, because $$V$$ is squared.

</details>

### Example 6: Sampling and resolution

A 12-bit ADC spans 0–10 V and samples at 100 Hz. (a) What is its resolution? (b) A 60 Hz hum gets into the signal.
At what frequency does it show up in the data?

<details markdown="1">
<summary>Solution</summary>

(a) $$10 / 2^{12} = 2.44$$ mV per count.

(b) 60 Hz is above the Nyquist limit of 50 Hz, so it aliases to $$\lvert 60 - 100 \rvert = 40$$ Hz. That's a fake
signal that wasn't really there at 40 Hz. A low-pass filter before the ADC, set below 50 Hz, would have stopped it.

</details>

### Example 7: RTD reading

A Pt100 RTD reads 138.5 Ω. What temperature is it?

<details markdown="1">
<summary>Solution</summary>

$$ T = \frac{R_T/R_0 - 1}{\alpha} = \frac{1.385 - 1}{0.00385} = 100\ ^\circ\text{C} $$

</details>

---

[← FE Resources](/fe_toc/)
