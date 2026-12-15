---
layout: page
title: FE Material Properties and Processing
permalink: /fe_materials/
description: My FE Mechanical study notes on stress-strain behavior, fracture, crystal structure and strengthening, the iron-carbon phase diagram, heat treatment, material families, processing, corrosion and materials selection.
mathjax: true
---

My notes on the **Material Properties and Processing** knowledge area (about 7–11 questions). This area is wide
but shallow. Most questions are either a quick calculation from a tensile test or a phase diagram, or a "which
material or process would you pick" question that comes down to knowing a few rules well.

If I had to keep one idea, it's this: **structure sets properties, and processing sets structure.** Heat treatment,
cold work and alloying all work by changing what's going on inside the metal at the scale of grains and
dislocations.

* TOC
{:toc}

## Stress–strain behavior

A tensile test pulls a sample and records load and stretch. The **engineering** values use the original size:

$$ \sigma = \frac{F}{A_0}, \qquad \varepsilon = \frac{\Delta L}{L_0} $$

**True** values use the current size. Before necking, assuming constant volume:

$$ \sigma_T = \sigma(1 + \varepsilon), \qquad \varepsilon_T = \ln(1 + \varepsilon) $$

What to read off the curve:

| Property | What it is | Notes |
|---|---|---|
| Elastic modulus, E | Slope of the straight first part | Set by atomic bonding. Alloying and heat treatment barely change it |
| Yield strength, σ_y | Start of permanent deformation | Usually found with the 0.2% offset line |
| Ultimate tensile strength | Peak of the engineering curve | Necking starts here |
| Ductility | %EL = (L_f − L_0)/L_0 × 100, or %RA from the area | How far it stretches before breaking |
| Resilience, U_r | Energy stored elastically per volume, σ_y²/(2E) | Area under the elastic part |
| Toughness | Total energy absorbed to fracture per volume | Area under the whole curve |

- **Poisson's ratio** $$\nu = -\varepsilon_{lat}/\varepsilon_{axial}$$, about 0.3 for most metals.
- **Shear modulus:** $$G = E / [2(1+\nu)]$$.
- **Hardness** is resistance to denting. For steels, a handy estimate is UTS (MPa) ≈ 3.45 × Brinell hardness.
- **Thermal expansion:** $$\Delta L = \alpha L \Delta T$$. Thermal stress is on the
  [thermal stress page](/fe_thermal_stress_vessels/).

## Fracture, fatigue and creep

**Fracture mechanics.** A crack concentrates stress at its tip. The stress intensity factor is

$$ K_I = Y \sigma \sqrt{\pi a} $$

where $$a$$ is the crack length (the full length for an edge crack, half the length for a crack in the middle of a
plate) and $$Y$$ is a geometry factor near 1. The part fails when $$K_I$$ reaches the **fracture toughness**
$$K_{Ic}$$, a material property in MPa·√m.

**Ductile vs. brittle.** Ductile failures stretch and neck first, and the fracture surface looks dull and fibrous
(cup and cone). Brittle failures snap with little warning, and the surface is flat and shiny.

**Ductile-to-brittle transition.** Many steels (body-centered cubic) turn brittle below a transition temperature.
The Charpy impact test finds it. Face-centered cubic metals like aluminum, copper and austenitic stainless steel
don't have a sharp transition, which is why they're used for cryogenic work.

**Fatigue.** Repeated loading well below yield can still grow a crack until the part breaks. Signs on the fracture
surface are "beach marks" spreading out from where the crack started. Steels have an **endurance limit**: below a
certain stress amplitude they can last forever. Aluminum doesn't, so it's designed for a set number of cycles.
Fatigue design with the Goodman line is on the [handbook notes page](/fe_handbook/).

**Creep.** Slow, permanent stretching under steady load at high temperature, roughly above 0.4 of the melting point
in kelvin. It matters for turbine blades, boiler tubes and lead or solder at room temperature.

## Crystal structure and strengthening

Most engineering metals have one of three crystal structures:

| Structure | Examples | Behavior |
|---|---|---|
| BCC (body-centered cubic) | Ferrite (α-iron), chromium, tungsten | Strong; can turn brittle when cold |
| FCC (face-centered cubic) | Austenite (γ-iron), aluminum, copper, nickel | Ductile, even when cold |
| HCP (hexagonal close-packed) | Titanium, magnesium, zinc | Fewer slip systems; less ductile at room temperature |

Metals deform by **dislocations** sliding through the crystal. Anything that blocks dislocations makes the metal
stronger, and usually less ductile:

- **Strain hardening (cold work):** deforming the metal creates more dislocations, and they tangle up.
- **Grain refinement:** grain boundaries block dislocations, so smaller grains mean higher strength. This is the
  Hall–Petch relation, $$\sigma_y = \sigma_0 + k_y d^{-1/2}$$, with $$d$$ the grain diameter.
- **Solid solution strengthening:** alloy atoms distort the lattice.
- **Precipitation (age) hardening:** tiny particles formed during heat treatment pin dislocations. This is how
  aluminum alloys like 6061-T6 and 7075-T6 get their strength.

**Annealing** undoes cold work. Heating above the recrystallization temperature (about 0.3–0.5 of the melting point
in kelvin) grows new, strain-free grains. **Hot working** happens above that temperature, so the metal doesn't
strain harden while it's being shaped. **Cold working** happens below it, so the part gets stronger and gets a
better surface finish.

## Phase diagrams and the lever rule

A binary phase diagram shows which phases exist at each temperature and composition. In a two-phase region, draw a
horizontal **tie line** at that temperature. Its ends give the composition of each phase, and the **lever rule**
gives how much of each:

$$ W_\alpha = \frac{C_\beta - C_0}{C_\beta - C_\alpha}, \qquad W_\beta = \frac{C_0 - C_\alpha}{C_\beta - C_\alpha} $$

The trick to remembering it: the fraction of one phase is the length of the tie line on the *opposite* side of the
overall composition $$C_0$$, divided by the whole line.

**Invariant reactions** (three phases in balance at one point):

- **Eutectic:** liquid → two solids, on cooling.
- **Eutectoid:** one solid → two other solids, on cooling.
- **Peritectic:** liquid + solid → a different solid.

### The iron–carbon diagram

The key numbers (wt% C):

| Point | Composition | Temperature |
|---|---|---|
| Eutectoid: austenite → ferrite + cementite (pearlite) | 0.76% C | 727 °C |
| Eutectic: liquid → austenite + cementite | 4.30% C | 1147 °C |
| Max carbon in ferrite | 0.022% C | 727 °C |
| Max carbon in austenite | 2.14% C | 1147 °C |
| Cementite (Fe₃C) | 6.70% C | — |

- **Steels** are below 2.14% C. **Cast irons** are above it.
- A steel below 0.76% C is **hypoeutectoid**: slowly cooled, it's ferrite plus pearlite. Above 0.76% C it's
  **hypereutectoid**: cementite plus pearlite.
- **Pearlite** is a layered mix of ferrite and cementite that forms from austenite at the eutectoid.

## Heat treatment of steel

| Process | What you do | What you get |
|---|---|---|
| Full anneal | Heat into austenite, cool slowly in the furnace | Coarse pearlite. Soft and easy to machine |
| Normalize | Heat into austenite, cool in still air | Finer pearlite. A bit stronger than annealed |
| Quench | Heat into austenite, cool fast in water or oil | **Martensite**. Very hard and brittle |
| Temper | Reheat quenched steel to 200–650 °C | Trades some hardness for much more toughness |
| Case harden | Carburize or nitride the surface | Hard, wear-resistant skin over a tough core |

- **Martensite** forms when carbon is trapped in the iron as it cools too fast to form pearlite. It doesn't show on
  the equilibrium phase diagram. To see when it forms, use a TTT or CCT diagram.
- **Hardenability** is how deep a steel can be hardened by quenching, not how hard it gets. The Jominy end-quench
  test measures it. Alloying elements like chromium, molybdenum and nickel raise hardenability.
- Maximum hardness depends mainly on carbon content.

## Material families

**Ferrous metals**
- **Plain carbon steels**, AISI/SAE 10xx: the last two digits are the carbon content in hundredths of a percent.
  1018 is 0.18% C, a mild steel. 1045 is a medium-carbon steel you can harden.
- **Alloy steels**, such as 4140 (chromium-molybdenum): stronger and more hardenable.
- **Stainless steels** have at least about 10.5% chromium, which forms a thin protective oxide.
  - 300 series (304, 316): austenitic, non-magnetic when annealed, very corrosion resistant. 316 adds molybdenum
    for salt water.
  - 400 series: ferritic or martensitic, magnetic. Martensitic grades like 440C can be hardened.
- **Cast irons:** gray iron (graphite flakes, good damping, brittle in tension), ductile iron (graphite nodules,
  much tougher), white iron (very hard, brittle).

**Nonferrous metals**
- **Aluminum:** about a third the density of steel, good corrosion resistance, no endurance limit. The 6xxx and
  7xxx series are precipitation hardened.
- **Copper and its alloys:** excellent electrical and thermal conductivity. Brass is copper–zinc; bronze is
  copper–tin.
- **Titanium:** high strength for its weight, very corrosion resistant, and expensive.

**Polymers**
- **Thermoplastics** (polyethylene, nylon, PEEK) soften when heated and can be remelted.
- **Thermosets** (epoxy, phenolics) cure into a cross-linked network and char instead of melting.
- **Elastomers** (rubber, silicone) are lightly cross-linked and stretch a lot.
- Below the **glass transition temperature** $$T_g$$, an amorphous polymer is stiff and glassy. Above it, it's soft
  and rubbery.

**Ceramics** are hard, stiff, heat resistant and strong in compression, but brittle and weak in tension.

**Composites** combine materials. For a fiber composite loaded along the fibers (equal strain, the upper bound):

$$ E_c = E_f V_f + E_m V_m $$

Loaded across the fibers (equal stress, the lower bound):

$$ \frac{1}{E_c} = \frac{V_f}{E_f} + \frac{V_m}{E_m} $$

## Manufacturing processes

| Family | Examples | Good for |
|---|---|---|
| Casting | Sand, die, investment | Complex shapes, large parts. Watch for porosity and shrinkage |
| Forming | Forging, rolling, extrusion, drawing, sheet metal | Strong parts with good grain flow; high volume |
| Machining | Turning, milling, drilling, grinding | Tight tolerances and good finish; wastes material |
| Joining | Welding, brazing, soldering, fasteners, adhesives | Assemblies. Welds leave a heat-affected zone |
| Additive | FDM, SLA, powder bed fusion | Complex, low-volume parts. Properties depend on build direction |
| Powder metallurgy | Press and sinter | Small, net-shape parts with controlled porosity |

**Machining rates.** For turning:

- cutting speed $$v = \pi D N$$
- material removal rate $$\text{MRR} = v f d$$

where $$D$$ is the work diameter, $$N$$ is the spindle speed, $$f$$ is the feed per revolution and $$d$$ is the
depth of cut. Keep the units consistent.

## Corrosion

Corrosion is an electrochemical cell. The **anode** gives up electrons and corrodes, the **cathode** is protected,
and an electrolyte (water, salt spray) completes the circuit.

**Galvanic corrosion** happens when two different metals touch in an electrolyte. The one that is more active
(anodic) on the galvanic series corrodes. In seawater, from most active to most noble:

> magnesium → zinc → aluminum → carbon steel → cast iron → stainless steel (active) → brass, copper →
> stainless steel (passive) → titanium → gold, platinum

- Metals further apart on the series corrode faster.
- **Area ratio matters.** A small anode next to a big cathode corrodes fast. Steel rivets in a copper sheet are a
  bad idea. Copper rivets in a steel sheet are much less bad.

**Other forms:** uniform attack, pitting, crevice corrosion, stress corrosion cracking (stress plus a specific
environment), intergranular corrosion (for example, "sensitized" stainless steel next to a weld) and erosion
corrosion.

**Protection:**
- Pick compatible metals, or insulate them from each other.
- Coatings: paint, plating, anodizing.
- **Galvanizing:** a zinc coating on steel. The zinc corrodes first, even where it's scratched.
- **Cathodic protection:** a sacrificial anode (zinc or magnesium) bolted to a hull or buried pipe, or an impressed
  current.
- Design: avoid crevices and pockets where water sits.

## Materials selection

To choose a material, write down what the part must do (be stiff, be strong), what you want to minimize (mass,
cost), and what you're free to change (usually one dimension). Then combine them into a **performance index**.
For minimum mass:

| Part | Must be | Maximize |
|---|---|---|
| Tie rod in tension | Stiff | E/ρ |
| Tie rod in tension | Strong | σ_y/ρ |
| Beam in bending | Stiff | E^(1/2)/ρ |
| Beam in bending | Strong | σ_y^(2/3)/ρ |
| Flat panel in bending | Stiff | E^(1/3)/ρ |

The exponents come from how the free dimension enters the mass and the stiffness. That's why aluminum and
composites win so clearly for bending parts but less clearly for ties.

## Common traps

- Using engineering stress when the question asks for true stress (or the other way round).
- Expecting heat treatment to raise the elastic modulus. It changes strength and hardness, not stiffness.
- Flipping the lever rule. The fraction of a phase uses the tie-line length on the *other* side of $$C_0$$.
- Mixing up hardenability (how deep) with hardness (how hard).
- Using the half-crack length for an edge crack. For an edge crack, $$a$$ is the full depth.
- Picking the wrong metal to corrode. The more active (anodic) one corrodes. The noble one is protected.
- Using °C instead of kelvin for "fraction of melting point" rules of thumb.

## Worked examples

All numbers are made up for practice.

### Example 1: Tensile test

A steel bar 10 mm in diameter has a 50 mm gauge length. At 10 kN it stretches 0.0303 mm. It yields at 23.6 kN,
peaks at 33.0 kN, and after fracture the gauge marks are 61.5 mm apart. Find E, σ_y, the UTS, %EL and the
modulus of resilience.

<details markdown="1">
<summary>Solution</summary>

$$ A_0 = \frac{\pi (10)^2}{4} = 78.54\ \text{mm}^2 $$

$$ E = \frac{F/A_0}{\Delta L / L_0} = \frac{10{,}000 / 78.54}{0.0303 / 50} = \frac{127.3\ \text{MPa}}{6.06\times10^{-4}} = 210\ \text{GPa} $$

$$ \sigma_y = \frac{23{,}600}{78.54} = 300\ \text{MPa}, \qquad \text{UTS} = \frac{33{,}000}{78.54} = 420\ \text{MPa} $$

$$ \%EL = \frac{61.5 - 50}{50}\times100 = 23\% $$

$$ U_r = \frac{\sigma_y^2}{2E} = \frac{(300\times10^6)^2}{2(210\times10^9)} = 215\ \text{kJ/m}^3 $$

</details>

### Example 2: Lever rule in a carbon steel

A 1040 steel (0.40% C) is cooled slowly to just below 727 °C. What fraction is pearlite? What fraction of the whole
is cementite?

<details markdown="1">
<summary>Solution</summary>

Just above 727 °C, it's ferrite (0.022% C) plus austenite (0.76% C). All of that austenite becomes pearlite:

$$ W_{pearlite} = \frac{0.40 - 0.022}{0.76 - 0.022} = 0.51 $$

So about half pearlite, half ferrite. For total cementite, use ferrite (0.022%) and cementite (6.70%) as the ends
of the tie line:

$$ W_{Fe_3C} = \frac{0.40 - 0.022}{6.70 - 0.022} = 0.057 $$

Under 6% of the steel is cementite, which is why a 0.40% C steel is still fairly ductile.

</details>

### Example 3: Critical crack size

A steel plate has $$K_{Ic} = 50$$ MPa·√m and carries a stress of 200 MPa. Taking $$Y = 1$$, how long can an
edge crack get before the plate fractures?

<details markdown="1">
<summary>Solution</summary>

$$ a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2 = \frac{1}{\pi}\left(\frac{50}{200}\right)^2 = 0.0199\ \text{m} \approx 20\ \text{mm} $$

An inspection method that reliably finds cracks well under 20 mm keeps this plate safe.

</details>

### Example 4: Fiber composite stiffness

A unidirectional carbon–epoxy laminate has 60% fibers by volume. $$E_f = 230$$ GPa and $$E_m = 3.5$$ GPa. Find the
modulus along and across the fibers.

<details markdown="1">
<summary>Solution</summary>

$$ E_{\parallel} = (230)(0.6) + (3.5)(0.4) = 139\ \text{GPa} $$

$$ E_{\perp} = \left(\frac{0.6}{230} + \frac{0.4}{3.5}\right)^{-1} = 8.6\ \text{GPa} $$

Across the fibers, the soft matrix carries the load and the laminate is about 16 times less stiff. That's why real
parts stack layers at different angles.

</details>

### Example 5: Light, stiff parts

Compare steel (E = 210 GPa, ρ = 7850 kg/m³), aluminum (70 GPa, 2700 kg/m³) and titanium (110 GPa, 4500 kg/m³)
for (a) a light, stiff tie rod and (b) a light, stiff beam.

<details markdown="1">
<summary>Solution</summary>

(a) For a tie, compare E/ρ:

$$ \text{steel: } 26.8, \quad \text{aluminum: } 25.9, \quad \text{titanium: } 24.4\ \ \text{MJ/kg} $$

They're almost the same. For a stiff tie, the lightest choice comes down to cost and joining, not the metal.

(b) For a beam, compare $$E^{1/2}/\rho$$. With steel as 1.0, aluminum scores 1.68 and titanium 1.26. An aluminum
beam with the same stiffness weighs about 40% less than the steel one, because it can be made deeper.

</details>

### Example 6: Galvanic pair

A boat has a stainless steel (passive) shaft with a bronze propeller, an aluminum outdrive and zinc blocks bolted to
the hull, all in seawater. Which part should corrode first, and is that the plan?

<details markdown="1">
<summary>Solution</summary>

Zinc is the most active metal in the system, so the zinc blocks corrode first. That's the plan: they're sacrificial
anodes, and as long as they're in good electrical contact they protect the aluminum, bronze and steel. Once the zinc
is used up, the aluminum outdrive becomes the anode and starts to corrode. So the zincs are replaced on a schedule.

</details>

---

[← FE Resources](/fe_toc/)
