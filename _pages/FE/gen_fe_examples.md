---
layout: page
title: FE General Examples
permalink: /general_fe_examples/
description: Original worked unit-conversion examples for the FE exam, covering lbm versus lbf, g_c, weight, energy and power in SI and US customary units.
mathjax: true
---

These are unit-conversion warm-ups I wrote for myself. The FE uses both SI and US customary units, and mixing up lbm
and lbf is one of the easiest ways to lose points. All of the problems and numbers here are my own.

### The one constant to remember

In US customary units, Newton's second law needs the constant
$$g_c = 32.174\ \text{lbm·ft/(lbf·s}^2)$$ (32.2 is fine for the exam) so that the units work out:
$$F = m a / g_c$$. In SI units no constant is needed, since 1 N = 1 kg·m/s².

A handy consequence: on Earth, where $$g \approx g_c$$ numerically, 1 lbm weighs 1 lbf. Anywhere else (the Moon, a
centrifuge, an accelerating elevator) it doesn't.

### Example 1: Weight on the Moon

A 25 lbm instrument package sits on the Moon, where $$g = 5.32\ \text{ft/s}^2$$. What does it weigh, in lbf?

<details markdown="1">
<summary>Solution</summary>

$$ W = \frac{m g}{g_c} = \frac{(25\ \text{lbm})(5.32\ \text{ft/s}^2)}{32.2\ \text{lbm·ft/(lbf·s}^2)} = 4.13\ \text{lbf} $$

The mass is still 25 lbm; only the weight changed.
</details>

### Example 2: Kinetic energy in US units

A 3200 lbm car travels at 60 mph. What is its kinetic energy in ft-lbf?

<details markdown="1">
<summary>Solution</summary>

First convert speed: 60 mph = 88 ft/s. Then divide by $$g_c$$ to get lbf rather than lbm·ft²/s²:

$$ E_k = \frac{m v^2}{2 g_c} = \frac{(3200\ \text{lbm})(88\ \text{ft/s})^2}{2\,(32.2\ \text{lbm·ft/(lbf·s}^2))} = 3.85\times10^{5}\ \text{ft-lbf} $$

Forgetting $$g_c$$ gives an answer 32 times too large, a common distractor.
</details>

### Example 3: Kinetic energy in SI

A 1500 kg car travels at 25 m/s. What is its kinetic energy?

<details markdown="1">
<summary>Solution</summary>

$$ E_k = \tfrac{1}{2} m v^2 = \tfrac{1}{2}(1500\ \text{kg})(25\ \text{m/s})^2 = 4.69\times10^{5}\ \text{J} = 469\ \text{kJ} $$

No conversion constant is needed: kg·m²/s² is already a joule.
</details>

### Example 4: Mass and weight across systems

A technician has a mass of 150 lbm. What are their mass in kg and their weight in N on Earth?

<details markdown="1">
<summary>Solution</summary>

$$ m = (150\ \text{lbm})(0.4536\ \text{kg/lbm}) = 68.0\ \text{kg} $$

$$ W = m g = (68.0\ \text{kg})(9.81\ \text{m/s}^2) = 667\ \text{N} $$

Check: 150 lbf × 4.448 N/lbf = 667 N, the same answer, because 1 lbm weighs 1 lbf at standard gravity.
</details>

### Example 5: Potential energy, then convert

A 200 lbm crate is lifted 12 ft on Earth. Find the change in potential energy in ft-lbf and in joules.

<details markdown="1">
<summary>Solution</summary>

$$ \Delta E_p = \frac{m g \Delta h}{g_c} = (200\ \text{lbm})\left(\frac{32.2}{32.2}\right)(12\ \text{ft}) = 2400\ \text{ft-lbf} $$

$$ 2400\ \text{ft-lbf} \times 1.356\ \text{J/(ft-lbf)} = 3.25\times10^{3}\ \text{J} $$
</details>

### Example 6: Power and pressure conversions

(a) A pump motor is rated 5 hp. What is that in kW? (b) A hydraulic line runs at 2.0 MPa. What is that in psi?

<details markdown="1">
<summary>Solution</summary>

(a) $$ 5\ \text{hp} \times 745.7\ \text{W/hp} = 3.73\ \text{kW} $$

(b) $$ \frac{2.0\times10^{6}\ \text{Pa}}{6895\ \text{Pa/psi}} = 290\ \text{psi} $$
</details>

For more worked examples by topic, see the [FE Resources](/fe_toc/) index.

---

[← FE Resources](/fe_toc/)
