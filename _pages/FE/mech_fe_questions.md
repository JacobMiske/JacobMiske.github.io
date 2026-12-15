---
layout: page
title: FE Mechanical Practice Questions
permalink: /mechanical_fe_questions/
description: Thirteen original FE Mechanical style multiple-choice practice problems with worked solutions, covering design, thermal-fluids, materials, controls and measurement.
mathjax: true
---

These are original practice problems I wrote in the style of the FE Mechanical exam. They
lean toward the discipline-specific areas (mechanical design, thermal-fluids, materials,
controls) that the general topic pages cover only lightly. Try each one with only a calculator
and the free NCEES FE Reference Handbook open, then expand the solution.

For topic notes and more worked examples see [Statics and Mechanics of Materials](/fe_statics_mechmat/),
[Dynamics and Vibrations](/fe_dynamics_vibrations/), [Thermodynamics](/fe_thermo/),
[Fluid Mechanics](/fe_fluids/) and [Heat Transfer](/fe_heat_transfer/).

### 1. Springs in series

Two springs with stiffnesses 200 N/mm and 300 N/mm are connected end to end. The equivalent
stiffness is most nearly:

- A: 100 N/mm
- B: 120 N/mm
- C: 250 N/mm
- D: 500 N/mm

<details markdown="1">
<summary>Solution</summary>

**B.** Springs in series carry the same force and their deflections add:

$$ \frac{1}{k_{eq}} = \frac{1}{200} + \frac{1}{300} \;\Rightarrow\; k_{eq} = 120\ \text{N/mm} $$

D is the parallel answer. The series value is always lower than the softest spring.

</details>

### 2. Helical compression spring

A helical spring has mean coil diameter D = 40 mm, wire diameter d = 5 mm and 10 active coils,
with G = 79.3 GPa. It carries an axial load of 500 N. Using the direct-shear factor
$$K_s = (2C+1)/(2C)$$, the maximum shear stress and the spring rate are most nearly:

- A: 407 MPa, 9.7 N/mm
- B: 433 MPa, 9.7 N/mm
- C: 433 MPa, 77 N/mm
- D: 866 MPa, 4.8 N/mm

<details markdown="1">
<summary>Solution</summary>

**B.** Spring index $$C = D/d = 8$$, so $$K_s = 17/16 = 1.0625$$.

$$ \tau = K_s\,\frac{8 F D}{\pi d^3} = 1.0625\,\frac{8(500)(40)}{\pi(5)^3} = 433\ \text{MPa} $$

$$ k = \frac{d^4 G}{8 D^3 N} = \frac{(5)^4(79{,}300)}{8(40)^3(10)} = 9.68\ \text{N/mm} $$

(units: mm and N/mm², so k comes out in N/mm). A forgets the factor $$K_s$$.

</details>

### 3. Ball bearing life

A ball bearing has a basic dynamic load rating of 30 kN and carries a steady radial load of
5 kN at 1800 rpm. Its L10 life in hours is most nearly:

- A: 333 h
- B: 1200 h
- C: 2000 h
- D: 3600 h

<details markdown="1">
<summary>Solution</summary>

**C.** For ball bearings the life exponent is 3:

$$ L_{10} = \left(\frac{C}{P}\right)^3 = \left(\frac{30}{5}\right)^3 = 216\ \text{million revolutions} $$

$$ \text{hours} = \frac{216\times10^6}{(1800)(60)} = 2000\ \text{h} $$

For a roller bearing the exponent would be 10/3.

</details>

### 4. Von Mises stress and factor of safety

A shaft surface point has a bending stress of 100 MPa and a torsional shear stress of 40 MPa.
The material yield strength is 250 MPa. The factor of safety against yielding by the distortion
energy theory is most nearly:

- A: 1.6
- B: 1.8
- C: 2.1
- D: 2.5

<details markdown="1">
<summary>Solution</summary>

**C.** For a normal stress plus a shear stress:

$$ \sigma' = \sqrt{\sigma^2 + 3\tau^2} = \sqrt{100^2 + 3(40)^2} = 121.7\ \text{MPa} $$

$$ n = \frac{S_y}{\sigma'} = \frac{250}{121.7} = 2.05 $$

The maximum shear stress (Tresca) theory would use $$\sqrt{\sigma^2 + 4\tau^2} = 128$$ MPa,
giving n = 1.95, which is slightly more conservative.

</details>

### 5. Fatigue with mean stress

A part sees an alternating stress of 100 MPa and a mean stress of 150 MPa. The fully corrected
endurance limit is 250 MPa and the ultimate strength is 600 MPa. The modified Goodman factor of
safety is most nearly:

- A: 1.25
- B: 1.54
- C: 2.50
- D: 4.00

<details markdown="1">
<summary>Solution</summary>

**B.**

$$ \frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}} = \frac{1}{n} \;\Rightarrow\; \frac{100}{250} + \frac{150}{600} = 0.65 \;\Rightarrow\; n = 1.54 $$

C ignores the mean stress entirely.

</details>

### 6. Thermal stress

A steel rod (E = 200 GPa, α = 12 × 10⁻⁶ /°C) is fixed between rigid walls with no initial stress
and is then heated by 50 °C. The stress in the rod is:

- A: 12 MPa tension
- B: 120 MPa tension
- C: 120 MPa compression
- D: 1200 MPa compression

<details markdown="1">
<summary>Solution</summary>

**C.** The walls prevent the free expansion, so the full thermal strain becomes mechanical strain:

$$ \sigma = E\alpha\,\Delta T = (200{,}000)(12\times10^{-6})(50) = 120\ \text{MPa} $$

Heating a restrained bar puts it in **compression**.

</details>

### 7. Pump power

A pump delivers 0.02 m³/s of water against a total head of 30 m with an overall efficiency of
75%. The required shaft power is most nearly:

- A: 4.4 kW
- B: 5.9 kW
- C: 7.8 kW
- D: 10.5 kW

<details markdown="1">
<summary>Solution</summary>

**C.**

$$ \dot{W} = \frac{\rho g Q h}{\eta} = \frac{(1000)(9.81)(0.02)(30)}{0.75} = 7.85\ \text{kW} $$

A multiplies by the efficiency instead of dividing.

</details>

### 8. Shaft power from torque

An engine produces 200 N·m of torque at 3000 rpm. The brake power is most nearly:

- A: 10 kW
- B: 31 kW
- C: 63 kW
- D: 600 kW

<details markdown="1">
<summary>Solution</summary>

**C.**

$$ P = T\omega = (200)\left(3000\cdot\frac{2\pi}{60}\right) = (200)(314.2) = 62.8\ \text{kW} $$

D multiplies by rpm directly without converting to rad/s.

</details>

### 9. Brayton cycle efficiency

An ideal air-standard Brayton cycle (k = 1.4) has a compressor pressure ratio of 10. The thermal
efficiency is most nearly:

- A: 37%
- B: 48%
- C: 60%
- D: 90%

<details markdown="1">
<summary>Solution</summary>

**B.**

$$ \eta = 1 - \frac{1}{r_p^{(k-1)/k}} = 1 - 10^{-0.2857} = 0.482 $$

C uses the Otto expression with 10 as a volume ratio ($$1 - 10^{-0.4} = 0.60$$).

</details>

### 10. Sensible heating of air

Air flowing at 1.2 kg/s (dry air basis) is heated from 10 °C to 30 °C with no change in
moisture content. Using c_p = 1.005 kJ/kg·K for the air (neglecting the small contribution of
the water vapor), the heating rate is most nearly:

- A: 12 kW
- B: 20 kW
- C: 24 kW
- D: 36 kW

<details markdown="1">
<summary>Solution</summary>

**C.**

$$ \dot{Q} = \dot{m}_a c_p \Delta T = (1.2)(1.005)(20) = 24.1\ \text{kW} $$

On the exam you might instead read the inlet and outlet enthalpies from the psychrometric chart
and use $$\dot{Q} = \dot{m}_a (h_2 - h_1)$$. The answer should be close.

</details>

### 11. Closed-loop system

A plant $$G(s) = \frac{10}{s+2}$$ is placed in a unity-feedback loop. The closed-loop time
constant and steady-state output for a unit step input are:

- A: 0.083 s, 0.83
- B: 0.083 s, 1.0
- C: 0.5 s, 5.0
- D: 12 s, 0.83

<details markdown="1">
<summary>Solution</summary>

**A.**

$$ T(s) = \frac{G}{1 + G} = \frac{10}{s + 12} = \frac{0.833}{(1/12)s + 1} $$

The time constant is 1/12 = 0.083 s. By the final value theorem the steady-state output is
$$T(0) = 10/12 = 0.833$$. The steady-state error of 0.167 is typical of a type-0 system under
proportional control.

</details>

### 12. Measurement uncertainty

Power is computed as P = VI from a voltage of 100 ± 1 V and a current of 10 ± 0.2 A
(independent errors). The uncertainty in power is most nearly:

- A: ±12 W
- B: ±22 W
- C: ±30 W
- D: ±300 W

<details markdown="1">
<summary>Solution</summary>

**B.** For a product, the relative uncertainties combine as a root sum of squares:

$$ \frac{u_P}{P} = \sqrt{\left(\frac{1}{100}\right)^2 + \left(\frac{0.2}{10}\right)^2} = \sqrt{0.0001 + 0.0004} = 0.0224 $$

$$ u_P = (0.0224)(1000\ \text{W}) = \pm 22\ \text{W} $$

C is the worst-case sum (1% + 2% = 3%).

</details>

### 13. Gear train

A 20-tooth pinion turning at 1200 rpm drives a 60-tooth gear. Ignoring losses, the gear speed
and the ratio of gear torque to pinion torque are:

- A: 400 rpm, 3
- B: 400 rpm, 1/3
- C: 3600 rpm, 1/3
- D: 3600 rpm, 3

<details markdown="1">
<summary>Solution</summary>

**A.** Speed scales inversely with tooth count: $$1200 \times 20/60 = 400$$ rpm. With no losses,
power is constant ($$T_1\omega_1 = T_2\omega_2$$), so the torque goes up by the same factor of 3
that the speed goes down.

</details>

---

[← FE Resources](/fe_toc/)
