---
layout: page
title: FE Fluid Mechanics
permalink: /fe_fluids/
description: My FE Mechanical study notes on fluid properties, hydrostatics, Bernoulli and the energy equation, pipe flow, momentum, compressible flow and pump scaling laws.
mathjax: true
---

My notes on the **Fluid Mechanics** knowledge area. The exam covers fluid properties,
statics, the energy and momentum equations, internal and external flow, compressible flow,
and pumps and fans (power, performance curves and scaling laws). The Moody diagram and
compressible-flow tables are in the NCEES FE Reference Handbook.

* TOC
{:toc}

## Fluid properties

- Density $$\rho$$ (kg/m³). Water is about 1000 kg/m³, air at room conditions about 1.2 kg/m³.
- Specific weight $$\gamma = \rho g$$ (N/m³). Specific gravity $$SG = \rho / \rho_{water}$$.
- Dynamic viscosity $$\mu$$ (Pa·s): $$\tau = \mu\,\frac{du}{dy}$$ for a Newtonian fluid.
- Kinematic viscosity $$\nu = \mu/\rho$$ (m²/s).
- Surface tension: capillary rise $$h = \frac{4\sigma\cos\beta}{\rho g d}$$ in a tube of diameter $$d$$.

## Fluid statics

$$ P = P_0 + \rho g h $$

Pressure increases linearly with depth and is the same at all points at the same elevation
in a continuous, static fluid. That rule is the whole trick for manometers: walk through the
tube adding $$\rho g h$$ going down and subtracting it going up.

**Force on a submerged plane surface:**

$$ F = P_c A = \rho g h_c A, \qquad y_{cp} = y_c + \frac{I_c}{y_c A} $$

- $$h_c$$ = depth of the centroid of the area
- $$y_c$$ = distance along the plane from the free surface to the centroid; $$y_{cp}$$ = to the center of pressure
- The center of pressure is always below the centroid.

**Buoyancy (Archimedes):** $$F_B = \rho_{fluid}\,g\,V_{displaced}$$.

## Conservation laws

**Continuity** (incompressible):

$$ Q = A_1 V_1 = A_2 V_2 $$

**Energy equation** between two points on a streamline, with pump head added and losses:

$$ \frac{P_1}{\rho g} + \frac{V_1^2}{2g} + z_1 + h_{pump} = \frac{P_2}{\rho g} + \frac{V_2^2}{2g} + z_2 + h_{turbine} + h_L $$

With no pump, turbine or losses this is **Bernoulli's equation**.

**Momentum equation** (steady control volume):

$$ \sum \vec{F} = \dot{m}\,(\vec{V}_{out} - \vec{V}_{in}) = \rho Q\,(\vec{V}_{out} - \vec{V}_{in}) $$

## Internal (pipe) flow

Reynolds number:

$$ Re = \frac{\rho V D}{\mu} = \frac{V D}{\nu} $$

Flow in a circular pipe is laminar below roughly 2000 to 2300 (2100 is a common textbook cutoff) and fully turbulent above about 4000.

**Darcy–Weisbach** head loss:

$$ h_f = f\,\frac{L}{D}\,\frac{V^2}{2g} $$

- Laminar flow: $$f = 64/Re$$ (independent of roughness)
- Turbulent flow: read $$f$$ from the Moody diagram using $$Re$$ and relative roughness $$\varepsilon/D$$
- Minor losses: $$h_m = K\,\frac{V^2}{2g}$$ for each fitting
- Non-circular ducts: use hydraulic diameter $$D_H = 4A/P_{wetted}$$

**Pump power:**

$$ \dot{W}_{fluid} = \rho g Q h, \qquad \dot{W}_{shaft} = \frac{\rho g Q h}{\eta_{pump}} $$

## External flow

$$ F_D = C_D\,\frac{\rho V^2}{2}\,A, \qquad F_L = C_L\,\frac{\rho V^2}{2}\,A $$

$$A$$ is the frontal area for bluff bodies and the planform area for airfoils, so check which one
a given $$C_D$$ is based on.

## Compressible flow

Speed of sound and Mach number for an ideal gas:

$$ c = \sqrt{k R T}, \qquad M = \frac{V}{c} $$

($$R$$ in J/(kg·K) and $$T$$ in K to get m/s.)

Stagnation temperature (adiabatic flow):

$$ \frac{T_0}{T} = 1 + \frac{k-1}{2} M^2 \qquad\text{or equivalently}\qquad T_0 = T + \frac{V^2}{2 c_p} $$

Stagnation pressure for isentropic flow follows from $$P_0/P = (T_0/T)^{k/(k-1)}$$. Across a
normal shock the flow goes from supersonic to subsonic and stagnation pressure drops; use the
normal-shock tables. Compressibility is usually negligible below about M = 0.3.

## Pumps, fans and scaling laws

For geometrically similar machines (or one machine at a different speed), with $$N$$ speed
and $$D$$ impeller diameter:

$$ \frac{Q_2}{Q_1} = \frac{N_2}{N_1}\left(\frac{D_2}{D_1}\right)^3 $$

$$ \frac{H_2}{H_1} = \left(\frac{N_2}{N_1}\right)^2\left(\frac{D_2}{D_1}\right)^2 $$

$$ \frac{\dot{W}_2}{\dot{W}_1} = \frac{\rho_2}{\rho_1}\left(\frac{N_2}{N_1}\right)^3\left(\frac{D_2}{D_1}\right)^5 $$

The operating point is where the pump curve crosses the system curve. Pumps in series add
head at the same flow; pumps in parallel add flow at the same head.

**Cavitation:** keep the available NPSH above the required NPSH from the pump curve.

## Common traps

- Gauge vs. absolute pressure: be consistent, especially with vapor pressure and NPSH.
- Using the radius instead of the diameter in $$A = \pi D^2/4$$ or in Reynolds number.
- Forgetting that velocity scales with $$1/D^2$$ when the diameter changes.
- Using Fanning friction factor in the Darcy equation. The Fanning value is one quarter of
  the Darcy value; the handbook equation uses Darcy.
- Momentum is a vector equation: a jet turned 180° has twice the momentum change of one
  turned 90° in one direction.
- Pump power scales with speed **cubed**, not squared.

## Worked examples

### Example 1: Hydrostatic pressure

What is the gauge pressure 10 m below the surface of a water tank?

<details markdown="1">
<summary>Solution</summary>

$$ P = \rho g h = (1000)(9.81)(10) = 98{,}100\ \text{Pa} = 98.1\ \text{kPa gauge} $$

Add atmospheric pressure (about 101.3 kPa) if absolute pressure is wanted: about 199 kPa.

</details>

### Example 2: Contraction in a horizontal pipe

Water flows at 2 m/s in a 100 mm pipe that contracts to 50 mm. Neglecting losses, what is the
pressure drop across the contraction?

<details markdown="1">
<summary>Solution</summary>

Continuity: $$V_2 = V_1 (D_1/D_2)^2 = 2(2)^2 = 8$$ m/s.

Bernoulli with $$z_1 = z_2$$:

$$ P_1 - P_2 = \frac{\rho}{2}(V_2^2 - V_1^2) = \frac{1000}{2}(64 - 4) = 30\ \text{kPa} $$

</details>

### Example 3: Pipe friction and pump power

Water ($$\nu = 1.0\times10^{-6}$$ m²/s) flows at 2 m/s through 100 m of 50 mm pipe. Take the Darcy
friction factor as 0.018. Find the Reynolds number, head loss, pressure drop and the pump
shaft power needed to overcome friction if the pump is 70% efficient.

<details markdown="1">
<summary>Solution</summary>

$$ Re = \frac{(2)(0.05)}{1.0\times10^{-6}} = 1.0\times10^{5} \quad \text{(turbulent)} $$

$$ h_f = 0.018\,\frac{100}{0.05}\,\frac{2^2}{2(9.81)} = 7.34\ \text{m}, \qquad \Delta P = \rho g h_f = 72.0\ \text{kPa} $$

$$ Q = \frac{\pi}{4}(0.05)^2(2) = 3.93\times10^{-3}\ \text{m}^3/\text{s} $$

$$ \dot{W}_{shaft} = \frac{\rho g Q h_f}{\eta} = \frac{(1000)(9.81)(3.93\times10^{-3})(7.34)}{0.70} = 404\ \text{W} $$

</details>

### Example 4: Jet on a plate and pump scaling

(a) A 25 mm water jet at 30 m/s strikes a flat plate normal to the jet and spreads out radially.
What force does it exert? (b) A pump running at 1750 rpm is sped up to 3500 rpm. By what factors
do flow, head and power change?

<details markdown="1">
<summary>Solution</summary>

(a) After impact the fluid has no velocity component in the jet direction, so

$$ F = \rho Q V = \rho A V^2 = (1000)\left(\frac{\pi}{4}(0.025)^2\right)(30)^2 = 442\ \text{N} $$

(b) The speed ratio is 2, so flow changes by 2×, head by 2² = 4× and power by 2³ = 8×.

</details>

### Example 5: Mach number

Air at 300 K moves at 250 m/s. Find the Mach number and stagnation temperature.

<details markdown="1">
<summary>Solution</summary>

$$ c = \sqrt{(1.4)(287)(300)} = 347\ \text{m/s}, \qquad M = \frac{250}{347} = 0.72 $$

$$ T_0 = 300 + \frac{250^2}{2(1005)} = 331\ \text{K} $$

M is well above 0.3, so compressibility matters here.

</details>

---

[← FE Resources](/fe_toc/)
