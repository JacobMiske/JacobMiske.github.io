---
layout: page
title: Refrigeration and HVAC
permalink: /fe_equations_ref_hvac/
description: My FE Mechanical notes on refrigeration and heat pump performance, the vapor-compression cycle and psychrometric HVAC processes.
mathjax: true
---

My equation notes for the refrigeration, heat pump and HVAC parts of the FE Mechanical
**Thermodynamics** knowledge area. The broader thermodynamics notes are on the
[Thermodynamics](/fe_thermo/) page. Refrigerant P–h diagrams, property tables and the
psychrometric chart are in the NCEES FE Reference Handbook.

## Coefficient of performance

For a refrigerator, the useful effect is the heat removed from the cold space, $$\dot{Q}_L$$:

$$ COP_{R} = \frac{\dot{Q}_{L}}{\dot{W}_{in}} $$

For a heat pump, the useful effect is the heat delivered to the warm space, $$\dot{Q}_H$$:

$$ COP_{HP} = \frac{\dot{Q}_{H}}{\dot{W}_{in}} = COP_R + 1 $$

since $$\dot{Q}_H = \dot{Q}_L + \dot{W}_{in}$$ by the first law.

Reversible (Carnot) limits, with absolute temperatures of the cold and hot reservoirs:

$$ COP_{R,max} = \frac{T_L}{T_H - T_L}, \qquad COP_{HP,max} = \frac{T_H}{T_H - T_L} $$

Unit conversions that come up constantly:

- 1 ton of refrigeration = 12,000 Btu/h ≈ 3.517 kW (the rate that melts one short ton of ice per day)
- Energy efficiency ratio: EER = (Btu/h of cooling) / (W of electrical input) = 3.412 × COP

## Vapor-compression cycle

States for the ideal cycle:

1. Saturated vapor leaves the evaporator and enters the compressor
2. Superheated vapor leaves the compressor at high pressure
3. Saturated liquid leaves the condenser
4. Liquid–vapor mixture leaves the expansion valve

Energy balances per unit mass of refrigerant:

$$ q_L = h_1 - h_4, \qquad w_{in} = h_2 - h_1, \qquad q_H = h_2 - h_3, \qquad h_4 = h_3 \;\;\text{(throttling)} $$

$$ COP_R = \frac{h_1 - h_4}{h_2 - h_1} $$

For the ideal cycle $$s_2 = s_1$$; with a compressor isentropic efficiency,
$$h_2 = h_1 + (h_{2s} - h_1)/\eta_c$$.

## Psychrometrics and HVAC processes

Air-conditioning calculations are done per unit mass of **dry air** $$\dot{m}_a$$, which is
constant through the device. The humidity ratio $$\omega$$ is kg of water vapor per kg of dry air.

**Sensible heating or cooling** (no moisture change, $$\omega_1 = \omega_2$$):

$$ \dot{Q} = \dot{m}_a\,(h_2 - h_1) $$

**Cooling and dehumidification** (moist air cooled below its dew point, condensate removed at
state 3):

$$ \dot{Q}_{out} = \dot{m}_a\left[(h_1 - h_2) - (\omega_1 - \omega_2)\,h_{f3}\right] $$

The condensate term is small and is sometimes neglected.

**Heating with humidification:** the same energy balance applies with water added. The water
mass balance is $$\dot{m}_w = \dot{m}_a(\omega_2 - \omega_1)$$.

**Adiabatic mixing** of two streams: both the humidity ratio and the enthalpy of the mixture
are mass-weighted averages, so the mixed state lies on the straight line between the two
inlet states on the psychrometric chart.

**Evaporative cooling:** approximately a constant wet-bulb temperature process.

## Common traps

- Using the heat-pump COP for a cooling question (or vice versa).
- Using °C in Carnot COP. Convert to kelvin.
- Basing psychrometric flow rates on total moist-air mass instead of dry-air mass.
- Forgetting that the expansion valve is isenthalpic: $$h_4 = h_3$$, not $$s_4 = s_3$$.

## Worked example: Vapor-compression refrigerator

An ideal vapor-compression cycle uses R-134a with refrigerant flow of 0.05 kg/s. Suppose the
property tables give these enthalpies: evaporator exit $$h_1 = 244.5$$ kJ/kg, compressor exit
$$h_2 = 280.0$$ kJ/kg, condenser exit $$h_3 = 108.3$$ kJ/kg. (These are illustrative values for
an evaporator near −10 °C and a condenser near 40 °C.) Find the refrigeration capacity,
compressor power, COP and capacity in tons.

<details markdown="1">
<summary>Solution</summary>

Throttling gives $$h_4 = h_3 = 108.3$$ kJ/kg.

$$ \dot{Q}_L = \dot{m}(h_1 - h_4) = 0.05(244.5 - 108.3) = 6.81\ \text{kW} $$

$$ \dot{W}_{in} = \dot{m}(h_2 - h_1) = 0.05(280.0 - 244.5) = 1.78\ \text{kW} $$

$$ COP_R = \frac{6.81}{1.78} = 3.84, \qquad \text{capacity} = \frac{6.81}{3.517} = 1.94\ \text{tons} $$

Check: $$\dot{Q}_H = 0.05(280.0 - 108.3) = 8.59$$ kW, which equals 6.81 + 1.78. ✓

</details>

---

[← FE Resources](/fe_toc/)
