---
layout: page
title: FE Heat Transfer
permalink: /fe_heat_transfer/
description: My FE Mechanical study notes on conduction, convection, radiation, thermal resistance networks, lumped-capacitance transients and heat exchangers.
mathjax: true
---

My notes on the **Heat Transfer** knowledge area: conduction, convection, radiation,
transient processes and heat exchangers. The single most useful idea is the **thermal
resistance network**. Once a problem is drawn as resistors in series and parallel, it is
just Ohm's law with $$\Delta T$$ as voltage and $$\dot{Q}$$ as current.

* TOC
{:toc}

## Conduction

Fourier's law (1-D):

$$ \dot{Q} = -k A \frac{dT}{dx} $$

- $$k$$ = thermal conductivity, W/(m·K)
- $$A$$ = area normal to the heat flow, m²

Thermal resistances (steady state, no generation):

$$ R_{wall} = \frac{L}{k A}, \qquad R_{cyl} = \frac{\ln(r_2/r_1)}{2\pi k L} $$

$$ R_{sphere} = \frac{r_2 - r_1}{4\pi k r_1 r_2}, \qquad R_{conv} = \frac{1}{h A} $$

$$ \dot{Q} = \frac{T_{\infty,1} - T_{\infty,2}}{\sum R} $$

For layers in series the resistances add. For parallel paths the conductances ($$1/R$$) add.
An overall coefficient is often defined by $$\dot{Q} = U A\,\Delta T$$ with $$U A = 1/\sum R$$.

**Critical radius of insulation:** for a cylinder, adding insulation increases heat loss until
the outer radius reaches $$r_{cr} = k_{ins}/h$$. This matters for thin wires and small tubes.

**Fins:** fin efficiency $$\eta_f = \dot{Q}_{fin} / \dot{Q}_{fin,\,ideal}$$, where the ideal fin
is entirely at the base temperature. Fin equations are in the handbook.

## Convection

Newton's law of cooling:

$$ \dot{Q} = h A (T_s - T_\infty) $$

$$h$$ (W/m²·K) comes from a correlation in terms of dimensionless groups:

| Group | Definition | Meaning |
|---|---|---|
| Nusselt, Nu | hL/k (fluid k) | convective vs. conductive transfer in the fluid |
| Reynolds, Re | VL/ν | inertial vs. viscous forces (forced convection) |
| Prandtl, Pr | ν/α = c_p μ / k | momentum vs. thermal diffusivity |
| Grashof, Gr | gβΔT L³/ν² | buoyancy vs. viscous forces (natural convection) |
| Rayleigh, Ra | Gr · Pr | natural convection driver |

Exam workflow: compute Re (or Ra) with properties at the film temperature, pick the
correlation that matches the geometry and regime, get Nu, then $$h = Nu\,k/L$$.

## Radiation

Blackbody emission and the gray-body exchange of a small object in large surroundings:

$$ E_b = \sigma T^4, \qquad \dot{Q} = \varepsilon \sigma A (T_s^4 - T_{sur}^4) $$

- $$\sigma = 5.67\times10^{-8}$$ W/(m²·K⁴)
- $$\varepsilon$$ = emissivity (0 to 1). For an opaque gray surface, absorptivity equals emissivity
  and $$\alpha + \rho + \tau = 1$$ reduces to $$\alpha + \rho = 1$$.
- Temperatures must be absolute.

Exchange between two black surfaces uses the view factor: $$\dot{Q}_{12} = A_1 F_{12}\,\sigma (T_1^4 - T_2^4)$$,
with reciprocity $$A_1 F_{12} = A_2 F_{21}$$ and the summation rule $$\sum_j F_{ij} = 1$$.

## Transient conduction

**Biot number** compares internal conduction resistance with surface convection resistance:

$$ Bi = \frac{h L_c}{k}, \qquad L_c = \frac{V}{A_s} $$

If $$Bi < 0.1$$ the body is nearly uniform in temperature and the **lumped capacitance**
model applies:

$$ \frac{T(t) - T_\infty}{T_i - T_\infty} = \exp\!\left(-\frac{t}{\tau}\right), \qquad \tau = \frac{\rho c V}{h A_s} $$

For a sphere $$L_c = D/6$$; for a long cylinder $$L_c = D/4$$.

## Heat exchangers

Log-mean temperature difference:

$$ \Delta T_{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}, \qquad \dot{Q} = U A F\,\Delta T_{lm} $$

- Counterflow: $$\Delta T_1 = T_{h,in} - T_{c,out}$$, $$\Delta T_2 = T_{h,out} - T_{c,in}$$
- Parallel flow: $$\Delta T_1 = T_{h,in} - T_{c,in}$$, $$\Delta T_2 = T_{h,out} - T_{c,out}$$
- $$F$$ = correction factor (1 for pure counterflow or parallel flow, or when one fluid is changing phase)

Energy balance on each stream: $$\dot{Q} = \dot{m} c_p \Delta T$$.

**Effectiveness–NTU** method (use it when outlet temperatures are unknown):

$$ \varepsilon = \frac{\dot{Q}}{\dot{Q}_{max}}, \qquad \dot{Q}_{max} = C_{min}(T_{h,in} - T_{c,in}), \qquad NTU = \frac{U A}{C_{min}} $$

where $$C = \dot{m} c_p$$ is each stream's heat capacity rate. The $$\varepsilon$$–NTU relations for
each configuration are in the handbook.

## Common traps

- Using °C in radiation. Convert to kelvin first.
- Using the wall thickness instead of $$V/A_s$$ for the Biot number characteristic length.
- Using the fluid's k in Biot (it should be the solid's) or the solid's k in Nusselt (it should be the fluid's).
- Getting the ΔT pairings backwards in LMTD for counterflow vs. parallel flow.
- Forgetting the convective resistances on either side of a wall.
- In the cylinder resistance $$\ln(r_2/r_1)/(2\pi k L)$$, L is the length of the pipe, not the
  insulation thickness.

## Worked examples

### Example 1: Composite wall

A 10 m² wall is made of 200 mm brick (k = 0.7 W/m·K) and 50 mm insulation (k = 0.04 W/m·K).
The inside air is at 20 °C with h = 10 W/m²·K; the outside air is at −5 °C with h = 25 W/m²·K.
Find the heat loss and inside surface temperature.

<details markdown="1">
<summary>Solution</summary>

$$ R_{i} = \frac{1}{(10)(10)} = 0.0100\ \text{K/W}, \qquad R_{brick} = \frac{0.2}{(0.7)(10)} = 0.0286\ \text{K/W} $$

$$ R_{ins} = \frac{0.05}{(0.04)(10)} = 0.125\ \text{K/W}, \qquad R_{o} = \frac{1}{(25)(10)} = 0.0040\ \text{K/W} $$

$$ \sum R = 0.1676\ \text{K/W}, \qquad \dot{Q} = \frac{20 - (-5)}{0.1676} = 149\ \text{W} $$

$$ T_{s,i} = 20 - \dot{Q} R_i = 20 - (149)(0.01) = 18.5\ ^\circ\text{C} $$

The insulation provides three quarters of the total resistance.

</details>

### Example 2: Insulated pipe

A pipe has an outer radius of 50 mm and is covered with insulation (k = 0.05 W/m·K) out to a
radius of 80 mm. The inner insulation surface is at 150 °C and the outer surface is at 30 °C.
Find the heat loss per meter of pipe.

<details markdown="1">
<summary>Solution</summary>

$$ \frac{\dot{Q}}{L} = \frac{2\pi k (T_1 - T_2)}{\ln(r_2/r_1)} = \frac{2\pi (0.05)(120)}{\ln(1.6)} = 80.2\ \text{W/m} $$

</details>

### Example 3: Radiation from a hot surface

A small gray object (ε = 0.8, A = 0.5 m²) at 500 K sits in a large room whose walls are at 300 K.
Find the net radiation heat loss.

<details markdown="1">
<summary>Solution</summary>

$$ \dot{Q} = (0.8)(5.67\times10^{-8})(0.5)\left(500^4 - 300^4\right) = 1.23\ \text{kW} $$

</details>

### Example 4: Quenching a steel ball

A 10 mm steel ball (ρ = 7800 kg/m³, c = 470 J/kg·K, k = 40 W/m·K) at 500 °C is cooled in 25 °C air
with h = 100 W/m²·K. How long until it reaches 100 °C?

<details markdown="1">
<summary>Solution</summary>

$$ L_c = \frac{D}{6} = 1.667\ \text{mm}, \qquad Bi = \frac{(100)(0.001667)}{40} = 0.0042 < 0.1 \;\checkmark $$

$$ \tau = \frac{\rho c L_c}{h} = \frac{(7800)(470)(0.001667)}{100} = 61.1\ \text{s} $$

$$ t = \tau \ln\frac{T_i - T_\infty}{T - T_\infty} = 61.1 \ln\frac{475}{75} = 113\ \text{s} $$

</details>

### Example 5: Counterflow heat exchanger

Hot oil enters at 150 °C and leaves at 90 °C. Water (2 kg/s, c_p = 4.18 kJ/kg·K) enters at 30 °C
and leaves at 70 °C in counterflow. With U = 500 W/m²·K, find the required area.

<details markdown="1">
<summary>Solution</summary>

$$ \dot{Q} = (2)(4.18)(70 - 30) = 334.4\ \text{kW} $$

$$ \Delta T_1 = 150 - 70 = 80\ \text{K}, \quad \Delta T_2 = 90 - 30 = 60\ \text{K}, \quad \Delta T_{lm} = \frac{80 - 60}{\ln(80/60)} = 69.5\ \text{K} $$

$$ A = \frac{\dot{Q}}{U\,\Delta T_{lm}} = \frac{334{,}400}{(500)(69.5)} = 9.62\ \text{m}^2 $$

</details>

---

[← FE Resources](/fe_toc/)
