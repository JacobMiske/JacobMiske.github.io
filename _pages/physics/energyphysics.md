---
layout: page
title: Energy Physics
permalink: /energyphysics/
description: Reading notes on Jaffe and Taylor's The Physics of Energy, covering mechanical, electromagnetic, thermal, solar and wind energy.
mathjax: true
---

Reading notes on *The Physics of Energy* by R. L. Jaffe and W. Taylor. Fuller treatments of several topics are on the
[Dynamics](/physics_dynamics/), [Circuits](/physics_circuits/) and [Thermodynamics](/physics_thermo/) pages.

## Chapter 2: Mechanical Energy

### 2.1: Kinetic Energy

$$
\begin{align*}
    E_{kin} = \frac{1}{2} mv^2
\end{align*}
$$

### 2.2: Potential Energy

#### 2.2.1: Forces and Potential Energy

$$
F = m \frac{d^2 x}{dt^2} = m \ddot{x}, \qquad F = -\frac{dV}{dx}
$$

#### 2.2.2 Work and Power

$$
W = \int F\, dx, \qquad P = \frac{dW}{dt} = F v
$$


## Chapter 3: Electromagnetic Energy

Review of 8.02 (MIT's introductory electricity and magnetism course): capacitor energy, resistive power and
transmission losses.

$$
C = \frac{\epsilon A}{d}, \qquad E_{EM} = \frac{1}{2} C V^2
$$

$$
P_{resistance} = \frac{V^2 (t)}{R}
$$

$$
R = \frac{\rho l}{A}
$$

Here $$\rho$$ is the resistivity [Ω·m], not a density.

Resistive losses over a transmission line of resistance $$R$$ delivering power $$P_L$$ at voltage $$V_{RMS}$$ (the
reason long-distance lines run at high voltage):

$$
\frac{P_{lost}}{P_{L}} \approx \frac{R P_L}{V_{RMS}^{2}}
$$

## Chapter 4: Waves and Light

Wave equation:

$$
\frac{\partial^2 f}{\partial t^2} = v^2 \frac{\partial^2 f}{\partial x^2}
$$

## Chapter 5: Thermodynamics I: Heat and Thermal Energy

### 5.1: What is Heat?

#### 5.1.3 Ideal Gases and the Equipartition Theorem

For a monatomic ideal gas, the mean kinetic energy per molecule can serve as a working definition of temperature.

$$
\langle E \rangle = \frac{1}{2} m \langle v^2 \rangle = \frac{3}{2} k_B T, \qquad k_B = 1.381\times10^{-23}\ \text{J/K}
$$

Gas constant is a function of Avogadro's number and Boltzmann's constant.

$$
R = N_A k_B = 8.314\ \text{J/(mol·K)}
$$

### 5.2: Pressure and Work

#### Worked example: thermal energy of argon gas
For one mole of argon (monatomic) at 300 K, $$U = \tfrac{3}{2} R T = 3.7$$ kJ. The thermal energy at 600 K is twice
this, so heating one mole from 300 K to 600 K at constant volume takes about 3.7 kJ.

### 5.3: First Law of Thermodynamics

$$
dU = \delta Q - \delta W, \qquad dU = \delta Q - p\, dV
$$

## Chapter 6: Heat Transfer

Conduction, convection, radiation.

Thermal resistance of a slab per unit area (the building "R-value"), with layers in series and in parallel:

$$
R = \frac{L}{k}, \qquad R_{total} = R_1 + R_2 + R_3, \qquad \frac{A}{R_{eff}} = \frac{A_1}{R_1} + \frac{A_2}{R_2} + \frac{A_3}{R_3}
$$

Radiative heat transfer from a surface of emissivity $$\epsilon$$ (1 for a blackbody):

$$
\frac{dQ}{dt} = \epsilon \sigma T^4 A
$$

## Chapter 7: Introduction to Quantum Physics


## Chapter 25: Photovoltaic Solar Cells
From 2005 to 2020, PV solar usage has doubled every two years or so. In 2016, worldwide
capacity was about 300 GW; average delivered power is about 15% of capacity (the capacity factor).


## Chapter 28: Wind, A highly valuable resource
Of the roughly 173,000 TW of sunlight reaching Earth, about 30% is reflected. The remaining roughly 120,000 TW becomes thermal energy.
Some of this thermal energy causes differences in temperature and pressure gradients which build to form wind.

In 2015, the US had about 74 GW of wind capacity. China had 145 GW of capacity.

Power density: the kinetic energy flux of wind through a unit area perpendicular to the flow is

$$
P_{wind} = \dfrac{1}{2} \rho v^2 \times v = \dfrac{1}{2} \rho v^3
$$

The Betz limit says a turbine can extract at most 16/27 (59%) of this flux. For a 10 m² rotor in a 10 m/s wind at
air density 1.17 kg/m³:

$$
P_{max} = \frac{16}{27}\cdot\frac{1}{2}\rho v^3 A = \dfrac{8}{27} (1.17\ \text{kg/m}^3)(10\ \text{m/s})^3 (10\ \text{m}^2) \approx 3.5\ \text{kW}
$$

[← Physics contents](/physics_toc/)
