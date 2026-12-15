---
layout: page
title: FE Handbook Notes
permalink: /fe_handbook/
description: My notes on navigating the NCEES FE Reference Handbook, with a section-by-section guide and the mechanical engineering equations I look up most.
mathjax: true
---

The NCEES FE Reference Handbook is the only reference allowed during the exam. It appears as a
searchable PDF on the exam computer. The handbook is free to download from your MyNCEES account
on [ncees.org](https://ncees.org/exams/fe-exam/). Practice with the same version you will see on
exam day, since section layout and equations change between versions. These notes are my map of
where things live and what I look up most, not a copy of the handbook.

**Tip:** the PDF search finds exact strings, so learn the handbook's own wording and section
names while studying. Then searching on exam day turns up the right page on the first try.

## Section-by-section guide

| Handbook area | What I use it for | My notes |
|---|---|---|
| Ethics and professional practice | model law and rules of conduct | read once before the exam |
| Mathematics | derivatives, integrals, Laplace transforms, numerical methods | [Math and Stats](/fe_math_stats/) |
| Probability and statistics | distributions, unit normal table, t table | [Math and Stats](/fe_math_stats/) |
| Engineering economics | factor formulas and interest tables | [Engineering Economics](/fe_econ/) |
| Statics | centroids and moments of inertia of shapes | [Statics and Mech of Materials](/fe_statics_mechmat/) |
| Dynamics | kinematics, mass moments of inertia, vibration | [Dynamics and Vibrations](/fe_dynamics_vibrations/) |
| Mechanics of materials | beam deflection tables, columns, stress transformation | [Statics and Mech of Materials](/fe_statics_mechmat/) |
| Thermodynamics | steam and refrigerant tables, P–h diagrams, psychrometric chart | [Thermodynamics](/fe_thermo/) |
| Fluid mechanics | Moody diagram, compressible-flow tables, pump laws | [Fluid Mechanics](/fe_fluids/) |
| Heat transfer | correlations, fin and transient charts, heat exchanger effectiveness | [Heat Transfer](/fe_heat_transfer/) |
| Materials | property tables, phase diagram and heat-treatment basics, corrosion | [Materials](/fe_materials/) |
| Instrumentation and controls | sensors, bridges, sampling, Laplace transforms and block diagrams | [Measurements and Controls](/fe_controls/) |
| Mechanical engineering | springs, bearings, gears, fatigue, HVAC, cycles | below |

## Mechanical Engineering

### Springs

#### Mechanical Springs

Shear stress in the wire of a helical compression spring:

$$ \tau = K_s \frac{8 F D}{\pi d^3}, \qquad K_s = \frac{2C + 1}{2C}, \qquad C = \frac{D}{d} $$

- $$F$$ = axial force, $$D$$ = mean coil diameter, $$d$$ = wire diameter
- $$C$$ = spring index; $$K_s$$ = direct-shear correction factor

Spring rate with $$N$$ active coils and shear modulus $$G$$:

$$ k = \frac{d^4 G}{8 D^3 N} $$

#### Equivalent Spring Constant

Springs in series:

$$ \frac{1}{k_{eq}} = \sum_i \frac{1}{k_i} $$

Springs in parallel:

$$ k_{eq} = \sum_i k_i $$

#### Spring Material

The minimum tensile strength of common spring wire falls as wire diameter increases. It is
fitted by an empirical power law:

$$ S_{ut} = \frac{A}{d^m} $$

The constants $$A$$ and $$m$$ for each material are tabulated in the handbook.

### Bearings

#### Ball Bearing Selection

Minimum required basic load rating:

$$ C = P L^{1/a} $$

- $$C$$ = basic dynamic load rating
- $$P$$ = equivalent radial design load
- $$L$$ = design life in millions of revolutions
- $$a$$ = 3 for ball bearings, 10/3 for roller bearings

### HVAC

Heating or cooling section (no moisture change), per unit mass flow of dry air:

$$ \dot{Q} = \dot{m}_a (h_2 - h_1) $$

Cooling and dehumidification:

$$ \dot{Q}_{out} = \dot{m}_a \left[ (h_1 - h_2) - h_{f3} (\omega_1 - \omega_2) \right] $$

Heating and humidification:

$$ \dot{Q}_{in} = \dot{m}_a (h_2 - h_1) $$

More detail is in my [refrigeration and HVAC notes](/fe_equations_ref_hvac/).

### Cycles and Processes

#### Internal Combustion Engines

Compression ratio and cutoff ratio (Diesel):

$$ r = \frac{V_1}{V_2}, \qquad r_c = \frac{V_3}{V_2} $$

Brake power:

$$ \dot{W}_b = 2 \pi T N $$

where $$T$$ is torque (N·m) and $$N$$ is rotational speed in **revolutions per second**. With N in
rpm, divide by 60.

#### Gas Turbines

Ideal air-standard Brayton cycle: isentropic compression (1→2), constant-pressure heat addition
(2→3), isentropic expansion (3→4) and constant-pressure heat rejection (4→1). With constant
specific heats and pressure ratio $$r_p = P_2/P_1$$:

$$ \eta_{Brayton} = 1 - \frac{1}{r_p^{(k-1)/k}} $$

Net work per unit mass is $$c_p\left[(T_3 - T_4) - (T_2 - T_1)\right]$$. The **back-work ratio**,
compressor work divided by turbine work, is large for gas turbines (often 40% or more). That is why
component efficiencies matter so much. A regenerator uses hot exhaust to preheat the compressed
air and improves efficiency when $$T_4 > T_2$$.

---

[← FE Resources](/fe_toc/)
