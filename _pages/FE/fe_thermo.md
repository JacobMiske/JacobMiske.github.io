---
layout: page
title: FE Thermodynamics
permalink: /fe_thermo/
description: My FE Mechanical study notes on ideal gases, the first and second laws, component efficiencies, power and refrigeration cycles, psychrometrics and combustion.
mathjax: true
---

My notes on the **Thermodynamics** knowledge area, one of the largest on the FE Mechanical
exam. Steam and refrigerant property tables, the psychrometric chart and the P–h diagrams
are all in the NCEES FE Reference Handbook, so practice *finding* values there quickly. The
companion page on [refrigeration and HVAC](/fe_equations_ref_hvac/) goes deeper on
COP and air-conditioning processes.

* TOC
{:toc}

## Properties

### Ideal gases

$$ P v = R T, \qquad P V = m R T, \qquad R = \frac{\bar{R}}{M} $$

- $$\bar{R}$$ = 8.314 kJ/(kmol·K), the universal gas constant
- For air, $$R$$ = 0.287 kJ/(kg·K), $$c_p \approx$$ 1.005 kJ/(kg·K), $$c_v \approx$$ 0.718 kJ/(kg·K), $$k = c_p/c_v \approx 1.4$$
- $$c_p - c_v = R$$; $$\Delta u = c_v \Delta T$$ and $$\Delta h = c_p \Delta T$$ (constant specific heats)
- **Always use absolute temperature (K or °R) and absolute pressure.**

Entropy change of an ideal gas with constant specific heats:

$$ s_2 - s_1 = c_p \ln\frac{T_2}{T_1} - R\ln\frac{P_2}{P_1} $$

Isentropic process of an ideal gas:

$$ \frac{T_2}{T_1} = \left(\frac{P_2}{P_1}\right)^{(k-1)/k} = \left(\frac{v_1}{v_2}\right)^{k-1}, \qquad P v^k = \text{constant} $$

### Pure substances (two-phase region)

Inside the vapor dome, pressure and temperature are not independent, so you need the
**quality** $$x$$ (mass fraction of vapor):

$$ y = y_f + x\,(y_g - y_f) = y_f + x\,y_{fg} $$

where $$y$$ is any of $$v$$, $$u$$, $$h$$ or $$s$$, and the subscripts f and g are saturated
liquid and saturated vapor values from the tables.

## The first law

**Closed system:**

$$ Q - W = \Delta U + \Delta KE + \Delta PE $$

Boundary work: $$W = \int P\,dV$$. Constant pressure: $$W = P\Delta V$$. Isothermal ideal gas:
$$W = m R T \ln(V_2/V_1)$$. Polytropic ($$Pv^n$$ = const, $$n \ne 1$$): $$W = \frac{P_2V_2 - P_1V_1}{1-n}$$.

**Steady-flow open system (control volume):**

$$ \dot{Q} - \dot{W} = \dot{m}\left[(h_2 - h_1) + \frac{V_2^2 - V_1^2}{2} + g(z_2 - z_1)\right] $$

Typical component simplifications:

| Component | Usual assumptions | Result |
|---|---|---|
| Turbine | adiabatic, negligible KE/PE | work out = m-dot times (h1 − h2) |
| Compressor / pump | adiabatic, negligible KE/PE | work in = m-dot times (h2 − h1) |
| Nozzle / diffuser | adiabatic, no work | enthalpy converts to kinetic energy |
| Throttling valve | adiabatic, no work | h2 = h1 |
| Heat exchanger | no work, insulated shell | energy lost by hot stream = energy gained by cold stream |

## The second law

The **Kelvin–Planck** statement: no cycle can convert heat from a single reservoir entirely
into work. The **Clausius** statement: heat does not flow from cold to hot without work input.

Carnot (reversible) limits between reservoirs at $$T_H$$ and $$T_L$$ (absolute):

$$ \eta_{Carnot} = 1 - \frac{T_L}{T_H} $$

$$ COP_{R,Carnot} = \frac{T_L}{T_H - T_L}, \qquad COP_{HP,Carnot} = \frac{T_H}{T_H - T_L} $$

For any refrigerator and heat pump operating between the same two spaces,
$$COP_{HP} = COP_R + 1$$.

Isentropic efficiencies:

$$ \eta_{turbine} = \frac{h_1 - h_{2,actual}}{h_1 - h_{2s}}, \qquad \eta_{compressor} = \frac{h_{2s} - h_1}{h_{2,actual} - h_1} $$

Note the inversion: a real turbine produces less than ideal work; a real compressor needs
more than ideal work.

## Cycles

| Cycle | Used for | Key idealization |
|---|---|---|
| Rankine | steam power plants | pump, boiler, turbine, condenser |
| Brayton | gas turbines, jet engines | isentropic compression and expansion, constant-pressure heat addition |
| Otto | spark-ignition engines | constant-volume heat addition |
| Diesel | compression-ignition engines | constant-pressure heat addition |
| Vapor-compression | refrigerators, heat pumps | compressor, condenser, expansion valve, evaporator |

Air-standard efficiencies (constant specific heats):

$$ \eta_{Otto} = 1 - \frac{1}{r^{k-1}}, \qquad \eta_{Brayton} = 1 - \frac{1}{r_p^{(k-1)/k}} $$

where $$r = V_1/V_2$$ is the compression ratio and $$r_p = P_2/P_1$$ is the pressure ratio.

For the Rankine cycle, work from table values:

$$ \eta_{th} = \frac{w_{turbine} - w_{pump}}{q_{in}}, \qquad w_{pump} \approx v_f\,(P_2 - P_1) $$

## Mixtures, psychrometrics and combustion

- **Ideal gas mixtures:** partial pressure equals mole fraction times total pressure
  (Dalton): $$P_i = y_i P$$.
- **Humidity ratio:** $$\omega = 0.622\,\frac{P_v}{P - P_v}$$ (kg water per kg dry air).
- **Relative humidity:** $$\phi = P_v / P_g$$, where $$P_g$$ is the saturation pressure at
  the dry-bulb temperature.
- Most HVAC questions are read straight off the psychrometric chart. See my
  [HVAC notes](/fe_equations_ref_hvac/).
- **Combustion:** balance C, then H, then O. Theoretical air for a hydrocarbon uses
  O₂ + 3.76 N₂ per mole of oxygen. Percent excess air = (actual air − theoretical) / theoretical.

## Common traps

- Using °C or gauge pressure in the ideal gas law.
- Mixing up $$c_p$$ and $$c_v$$: use $$c_v$$ for a rigid tank (closed, constant volume) and
  $$c_p$$ for constant-pressure processes and flow streams (enthalpy).
- Inverting the isentropic efficiency for compressors vs. turbines.
- Reporting COP as a percentage, or forgetting that it can exceed 1.
- Sign convention: these notes use Q into the system and W out of the system as positive.
  Some references differ, so check before plugging in.
- For steam, assuming ideal-gas behavior. Use the tables.

## Worked examples

### Example 1: Heating a rigid tank

A rigid 0.5 m³ tank contains air at 100 kPa and 300 K. It is heated to 600 K. Find the mass of
air, the final pressure and the heat added.

<details markdown="1">
<summary>Solution</summary>

$$ m = \frac{P V}{R T} = \frac{(100)(0.5)}{(0.287)(300)} = 0.581\ \text{kg} $$

Constant volume, so $$P_2 = P_1 (T_2/T_1) = 200$$ kPa.

No boundary work in a rigid tank, so

$$ Q = m c_v (T_2 - T_1) = (0.581)(0.718)(300) = 125\ \text{kJ} $$

</details>

### Example 2: Compressor with isentropic efficiency

Air enters a compressor at 100 kPa and 300 K and leaves at 800 kPa. The isentropic efficiency is
85%. Find the actual work per unit mass and the actual exit temperature (k = 1.4,
c_p = 1.005 kJ/kg·K).

<details markdown="1">
<summary>Solution</summary>

Isentropic exit temperature:

$$ T_{2s} = 300\,(8)^{0.4/1.4} = 543.4\ \text{K} $$

$$ w_s = c_p (T_{2s} - T_1) = 1.005(243.4) = 244.6\ \text{kJ/kg} $$

$$ w_{actual} = \frac{w_s}{\eta_c} = \frac{244.6}{0.85} = 287.8\ \text{kJ/kg} $$

$$ T_{2} = T_1 + \frac{w_{actual}}{c_p} = 300 + 286.4 = 586\ \text{K} $$

</details>

### Example 3: Otto cycle and Carnot limit

An air-standard Otto cycle has a compression ratio of 9. (a) What is its thermal efficiency?
(b) A different engine runs between 800 K and 300 K reservoirs and claims 65% efficiency. Is that
possible?

<details markdown="1">
<summary>Solution</summary>

(a)

$$ \eta_{Otto} = 1 - 9^{-0.4} = 0.585 = 58.5\% $$

(b)

$$ \eta_{Carnot} = 1 - \frac{300}{800} = 0.625 $$

The claimed 65% exceeds the Carnot limit of 62.5%, so it violates the second law.

</details>

### Example 4: Refrigerator COP

A refrigerator removes 5 kW from a cold space at −10 °C and rejects heat to a 35 °C room while
drawing 1.25 kW of electrical power. Find its COP, the heat rejected and the Carnot COP for
the same temperatures.

<details markdown="1">
<summary>Solution</summary>

$$ COP_R = \frac{\dot{Q}_L}{\dot{W}} = \frac{5}{1.25} = 4.0, \qquad \dot{Q}_H = \dot{Q}_L + \dot{W} = 6.25\ \text{kW} $$

Convert to kelvin: $$T_L = 263.15$$ K, $$T_H = 308.15$$ K.

$$ COP_{R,Carnot} = \frac{263.15}{308.15 - 263.15} = 5.85 $$

The real unit reaches about 68% of the Carnot COP.

</details>

---

[← FE Resources](/fe_toc/)
