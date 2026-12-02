---
layout: page
title: Thermodynamics Fundamentals
permalink: /physics_thermo/
description: The zeroth through third laws of thermodynamics, ideal gases, entropy, heat engines and heat transfer with worked examples.
mathjax: true
---

Thermodynamics is bookkeeping for energy and entropy. It does not care about the microscopic details of a system,
which is exactly why it is so widely useful: the same laws govern a steam turbine, a refrigerator and a reactor core.

### Constants

- Boltzmann constant $$k_B = 1.380\,649\times10^{-23}$$ J/K (exact)
- Avogadro constant $$N_A = 6.022\,140\,76\times10^{23}$$ 1/mol (exact)
- Gas constant $$R = N_A k_B = 8.314$$ J/(mol·K)
- Stefan-Boltzmann constant $$\sigma = 5.670\times10^{-8}$$ W/(m²·K⁴)
- Specific heat of liquid water $$c_p \approx 4186$$ J/(kg·K)

### The laws

**Zeroth law.** If A is in thermal equilibrium with C, and B is in equilibrium with C, then A and B are in equilibrium
with each other. This is what makes temperature, and thermometers, meaningful.

**First law** (energy conservation for a closed system):

$$
\Delta U = Q - W
$$

- $$U$$: internal energy [J]; $$Q$$: heat added to the system [J]; $$W$$: work done *by* the system [J]

For quasi-static boundary work, $$W = \int p\, dV$$. (Chemistry texts often write $$\Delta U = Q + W$$ with $$W$$ done
*on* the system; same physics, opposite sign convention.) For flowing systems such as turbines and pumps, the
convenient form uses enthalpy $$H = U + pV$$: at steady state,
$$\dot{Q} - \dot{W}_{shaft} = \dot{m}\,\Delta\!\left(h + \tfrac{1}{2}v^2 + g z\right)$$.

**Second law.** The entropy of an isolated system never decreases:

$$
dS \ge \frac{\delta Q}{T}, \qquad \Delta S_{universe} \ge 0
$$

- $$S$$: entropy [J/K]; $$T$$: absolute temperature [K]

Equality holds only for reversible processes. Practical consequences: heat flows spontaneously only from hot to cold,
and no engine operating between two reservoirs can beat the Carnot efficiency:

$$
\eta_{Carnot} = 1 - \frac{T_C}{T_H}, \qquad \text{COP}_{refrigerator,\,Carnot} = \frac{T_C}{T_H - T_C}
$$

**Third law.** The entropy of a perfect crystal approaches zero as $$T \to 0$$ K, and absolute zero cannot be reached
in a finite number of steps.

### Ideal gas

$$
p V = n R T = N k_B T
$$

- $$p$$: pressure [Pa]; $$V$$: volume [m³]; $$n$$: amount [mol]; $$N$$: number of molecules

For a monatomic ideal gas the mean translational kinetic energy per molecule is
$$\tfrac{1}{2} m \langle v^2 \rangle = \tfrac{3}{2} k_B T$$, so $$U = \tfrac{3}{2} n R T$$. Diatomic gases near room
temperature add two rotational degrees of freedom: $$U = \tfrac{5}{2} n R T$$.

Useful ideal-gas processes (with $$\gamma = c_p/c_v$$, 1.67 for monatomic gases, about 1.40 for air):

| Process | Holds constant | Work done by gas |
|---|---|---|
| Isobaric | p | p ΔV |
| Isochoric | V | 0 |
| Isothermal | T | nRT ln(V₂/V₁) |
| Adiabatic (reversible) | p V^γ | (p₁V₁ − p₂V₂)/(γ − 1) |

For a reversible adiabatic process, $$T V^{\gamma-1}$$ is also constant.

### Entropy changes worth memorizing

$$
\Delta S_{heating} = m c \ln\frac{T_2}{T_1}, \qquad \Delta S_{ideal\ gas,\ isothermal} = n R \ln\frac{V_2}{V_1}, \qquad \Delta S_{reservoir} = \frac{Q}{T}
$$

### Heat transfer in one line each

- Conduction (Fourier): $$\dot{Q} = k A \, \Delta T / L$$, with conductivity $$k$$ [W/(m·K)]
- Convection (Newton cooling): $$\dot{Q} = h A\, (T_s - T_\infty)$$, with film coefficient $$h$$ [W/(m²·K)]
- Radiation: $$\dot{Q} = \epsilon \sigma A \left(T_s^4 - T_{surr}^4\right)$$, with emissivity $$0 \le \epsilon \le 1$$

### Intuition and common mistakes

- **Always use kelvin** in ideal gas law, Carnot efficiency, entropy and radiation formulas. Temperature *differences*
  are the same in °C and K, absolute values are not.
- **Heat and work are not properties.** A system *has* internal energy; it does not *have* heat. That is why
  $$\delta Q$$ and $$\delta W$$ are inexact differentials.
- **Local entropy can decrease** (a refrigerator, a freezing ice cube); the entropy of the universe cannot.
- **Carnot is a ceiling, not a target.** Real plants reach roughly 60–70% of it because of finite temperature
  differences in heat exchangers, friction, and pressure drops.

### Worked examples

**Example 1: Air in a room-sized box.** How many moles and what mass of air are in 1 m³ at 101.325 kPa and 20 °C?
(Molar mass of air 28.97 g/mol.)

$$
n = \frac{pV}{RT} = \frac{(101\,325)(1)}{(8.314)(293.15)} = 41.6\ \text{mol}, \qquad m = (41.6)(0.02897) = 1.20\ \text{kg}
$$

**Example 2: Carnot limit for a light-water reactor plant.** A PWR delivers heat at about 320 °C and rejects it near
27 °C. What is the Carnot limit?

$$
\eta_{Carnot} = 1 - \frac{300.15}{593.15} = 0.49
$$

Actual PWR plants achieve about 33% thermal efficiency, because the steam generated on the secondary side is well below
the primary coolant temperature and the Rankine cycle is not a Carnot cycle.

**Example 3: Entropy of heating water.** 1.0 kg of water is heated from 20 °C to 80 °C by contact with a reservoir at
80 °C. Find $$Q$$, $$\Delta S$$ of the water, and $$\Delta S$$ of the universe.

$$
Q = m c \Delta T = (1)(4186)(60) = 2.51\times10^{5}\ \text{J}
$$

$$
\Delta S_{water} = (1)(4186)\ln\frac{353.15}{293.15} = +779\ \text{J/K}, \qquad
\Delta S_{reservoir} = -\frac{2.51\times10^{5}}{353.15} = -711\ \text{J/K}
$$

$$
\Delta S_{universe} = +68\ \text{J/K} > 0
$$

The process is irreversible because heat crossed a finite temperature difference.

**Example 4: Adiabatic compression.** Air at 300 K is compressed reversibly and adiabatically to one tenth of its volume
(as in a diesel cylinder). Final temperature:

$$
T_2 = T_1 \left(\frac{V_1}{V_2}\right)^{\gamma - 1} = 300 \cdot 10^{0.4} = 754\ \text{K}
$$

Hot enough to ignite diesel fuel without a spark plug.

### Related pages

- [Energy Physics notes](/energyphysics/)
- [Nuclear Fission, Fusion and Reactivity](/physics_nuclear/)

[← Physics contents](/physics_toc/)
