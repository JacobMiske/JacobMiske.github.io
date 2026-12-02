---
layout: page
title: Nuclear Fission, Fusion and Reactivity
permalink: /physics_nuclear/
description: Binding energy, fission and fusion energetics, the multiplication factor, reactivity units, delayed neutrons, reactor kinetics and xenon poisoning with worked examples.
mathjax: true
---

This page collects the nuclear physics an engineer needs to reason about how a fission reactor behaves: where the
energy comes from, what keeps the chain reaction controllable, and why a reactor's behavior hours after shutdown depends
on what it was doing before. For a broader survey see the [8.21 nuclear overview notes](/821L19/).

### Constants and conversions

- Atomic mass unit $$1\ \text{u} = 1.660\,539\times10^{-27}$$ kg $$= 931.494$$ MeV/c²
- Neutron mass $$m_n = 1.008\,665$$ u; hydrogen-1 atom $$m_H = 1.007\,825$$ u
- $$1\ \text{MeV} = 1.602\,177\times10^{-13}$$ J
- $$1\ \text{barn} = 10^{-24}\ \text{cm}^2 = 10^{-28}\ \text{m}^2$$
- Thermal neutron: $$E = 0.0253$$ eV, $$v = 2200$$ m/s (at 20 °C)

### Nuclear size and binding energy

Nuclei are roughly uniform-density spheres with radius $$R \approx r_0 A^{1/3}$$, $$r_0 \approx 1.2$$ fm, where $$A$$ is
the mass number. A nucleus weighs less than its separated protons and neutrons; the difference, times $$c^2$$, is the
**binding energy**:

$$
B(Z, A) = \left[ Z\, m_H + (A - Z)\, m_n - M_{atom}(Z, A) \right] c^2
$$

- $$Z$$: proton number; $$A - Z = N$$: neutron number; $$M_{atom}$$: neutral atomic mass [u]. Using atomic masses with
  $$m_H$$ (rather than the bare proton mass) makes the electron masses cancel.

Binding energy per nucleon, $$B/A$$, rises steeply for light nuclei, peaks near 8.8 MeV around iron and nickel
(A ≈ 56–62), and falls slowly to about 7.6 MeV for uranium. **Fusing light nuclei or splitting heavy ones both move
toward the peak and release energy.** The semi-empirical (liquid drop) mass formula explains the shape: a volume term
that favors binding, minus surface, Coulomb, asymmetry and pairing corrections; the Coulomb term is what drags
$$B/A$$ down for heavy nuclei and makes them fissionable.

### Fission

A thermal neutron absorbed by U-235 forms an excited U-236 nucleus that usually splits into two unequal fragments
(mass peaks near A ≈ 95 and A ≈ 140), plus on average about 2.4 neutrons. Roughly 200 MeV is released per fission;
most of it (about 165–170 MeV) appears as kinetic energy of the fragments and is deposited as heat within micrometres
of the fission site. The rest is carried by prompt neutrons and gammas, and later by beta and gamma decay of the
fission products; the antineutrinos (about 10 MeV) escape. The fission-product decay heat is why a shut-down core still
needs cooling: it is roughly 6–7% of full power immediately after shutdown and decays over hours to days.

- **Fissile** nuclides fission with thermal neutrons: U-233, U-235, Pu-239, Pu-241.
- **Fertile** nuclides become fissile after neutron capture and beta decay: U-238 → Pu-239, Th-232 → U-233.
- Natural uranium is 0.72% U-235 by atom; the rest is almost entirely U-238. Light-water reactors use fuel enriched to
  a few percent U-235; heavy-water and graphite-moderated reactors can run on natural uranium.

### Fusion

Light nuclei must get close enough for the short-range strong force to act, which means overcoming their Coulomb
repulsion. The easiest reaction is deuterium-tritium:

$$
^{2}\text{H} + {}^{3}\text{H} \rightarrow {}^{4}\text{He}\ (3.5\ \text{MeV}) + n\ (14.1\ \text{MeV}), \qquad Q = 17.6\ \text{MeV}
$$

Plasma temperatures of order 10–20 keV (100–200 million K) are needed. A useful figure of merit for a D-T plasma
reaching ignition is the **Lawson triple product**

$$
n\, T\, \tau_E \gtrsim 3\times10^{21}\ \text{keV·s/m}^3
$$

- $$n$$: ion density [1/m³]; $$T$$: ion temperature [keV]; $$\tau_E$$: energy confinement time [s]

### The multiplication factor

The effective multiplication factor is the ratio of neutrons in one generation to the previous one:

$$
k_{eff} = \frac{\text{neutrons produced in generation } i+1}{\text{neutrons produced in generation } i}
= \frac{\text{production rate}}{\text{absorption rate} + \text{leakage rate}}
$$

$$k_{eff} < 1$$ is subcritical, $$= 1$$ critical (steady power), $$> 1$$ supercritical. For a thermal reactor it is
traditionally factored with the **six-factor formula**:

$$
k_{eff} = \eta\, f\, p\, \varepsilon\, P_{FNL}\, P_{TNL}
$$

- $$\eta$$: neutrons produced per thermal neutron absorbed in fuel (about 2.07 for pure U-235; lower for low-enriched fuel)
- $$f$$: thermal utilization, fraction of thermal absorptions that occur in fuel
- $$p$$: resonance escape probability, fraction of neutrons that slow down without being captured in U-238 resonances
- $$\varepsilon$$: fast fission factor, extra neutrons from fast fission (slightly above 1)
- $$P_{FNL}, P_{TNL}$$: fast and thermal non-leakage probabilities

The first four alone give $$k_\infty$$ for an infinite medium.

### Reactivity and its units

Reactivity measures fractional departure from criticality:

$$
\rho = \frac{k_{eff} - 1}{k_{eff}}
$$

It is dimensionless and is quoted in several equivalent ways:

- $$\Delta k/k$$ or %$$\Delta k/k$$ (the raw value or times 100)
- pcm (per cent mille): $$1\ \text{pcm} = 10^{-5}$$
- **dollars**: $$\rho\,[\$] = \rho / \beta_{eff}$$, with 100 cents to the dollar

Dollars are the operationally meaningful unit because they measure reactivity relative to the delayed neutron
fraction, which (as below) sets how fast the reactor responds. One dollar is **prompt critical** by definition, for any
fuel.

### Delayed neutrons

About 99.35% of U-235 fission neutrons are emitted within about $$10^{-14}$$ s. The remaining fraction
$$\beta$$ come from beta decay of certain fission products (**precursors**, e.g. Br-87 and I-137), seconds to about a
minute later. They are conventionally lumped into six groups:

| Group | Half-life (s) | Fraction of delayed neutrons |
|---|---|---|
| 1 | 55.7 | 0.033 |
| 2 | 22.7 | 0.219 |
| 3 | 6.2 | 0.196 |
| 4 | 2.3 | 0.395 |
| 5 | 0.61 | 0.115 |
| 6 | 0.23 | 0.042 |

(Approximate values for thermal fission of U-235.) Total delayed neutron fractions:

- U-235: $$\beta \approx 0.0065$$
- Pu-239: $$\beta \approx 0.0021$$
- U-233: $$\beta \approx 0.0026$$

The **effective** fraction $$\beta_{eff}$$ used in kinetics weights delayed neutrons by their importance (they are born
at lower energy than prompt neutrons) and by the mix of fissioning nuclides, so it drifts downward over a core's life as
Pu-239 builds in. It is a core-specific number.

Why delayed neutrons make control possible: the prompt neutron generation time $$\Lambda$$ in a thermal reactor is of
order $$10^{-5}$$ to $$10^{-4}$$ s. If all neutrons were prompt, a reactivity of just 0.001 would give a period of
$$\Lambda/\rho \approx 0.1$$ s, which is far too fast for any mechanical control system. With delayed neutrons, the
average time between generations is dominated by the precursor mean life (about 13 s weighted over the six groups for
U-235), and the same 0.001 gives a period of about a minute.

### Point kinetics

With one effective delayed group (decay constant $$\lambda \approx 0.08\ \text{s}^{-1}$$), the reactor power $$P$$ and
precursor concentration $$C$$ obey

$$
\frac{dP}{dt} = \frac{\rho - \beta}{\Lambda} P + \lambda C, \qquad
\frac{dC}{dt} = \frac{\beta}{\Lambda} P - \lambda C
$$

After a step reactivity insertion there are two time scales:

**1. Prompt jump (or drop).** Within a few multiples of $$\Lambda$$ the power changes almost instantly, before the
precursors have had time to change:

$$
\frac{P_1}{P_0} \approx \frac{\beta - \rho_0}{\beta - \rho_1}
\qquad \text{(from critical, } \rho_0 = 0\text{:}\quad \frac{P_1}{P_0} = \frac{\beta}{\beta - \rho}\text{)}
$$

**2. Stable period.** Afterwards the power changes exponentially, $$P(t) \propto e^{t/\tau}$$, with the **reactor
period** $$\tau$$ [s]. For $$\rho$$ well below $$\beta$$, the one-group estimate is

$$
\tau \approx \frac{\beta - \rho}{\lambda \rho}
$$

The exact relation between $$\rho$$ and $$\tau$$ with all six groups is the **inhour equation**,

$$
\rho = \frac{\Lambda}{\tau} + \sum_{i=1}^{6} \frac{\beta_i}{1 + \lambda_i \tau}
$$

and it is how control-rod worth curves are measured from observed periods. Two useful limits:

- **Above prompt critical** ($$\rho > \beta$$), the prompt neutrons alone sustain the growth and $$\tau \approx \Lambda/(\rho - \beta)$$: milliseconds to tens of milliseconds. This is the regime reactor design and operating limits exist to keep far away from.
- **After a large negative insertion (scram)**, power drops promptly to a small fraction, then can fall no faster than
  the longest-lived precursor group decays, a period of about −80 s (1/λ₁ for the 55.7 s group).

Operators often read **startup rate** in decades per minute (dpm) and **doubling time** instead of period:

$$
\text{SUR} = \frac{60 \log_{10} e}{\tau} = \frac{26.06}{\tau\ [\text{s}]}\ \text{dpm}, \qquad
T_{2} = \tau \ln 2
$$

### Reactivity feedback (briefly)

Reactivity is not only set by control rods. Fuel temperature (Doppler broadening of U-238 resonances), moderator
temperature and density, and voids all change $$k_{eff}$$. Well-designed thermal reactors have **negative** fuel and
moderator temperature coefficients, so a power increase heats the core and pulls reactivity down: a built-in
stabilizing feedback. Coefficients are quoted in pcm/K or ¢/K.

### Xenon and samarium poisoning

Xe-135 has the largest thermal absorption cross section of any common nuclide, about $$2.65\times10^{6}$$ barns. It is
produced mostly from decay of fission-product iodine, with a small direct yield:

$$
\text{fission} \rightarrow\ ^{135}\text{Te} \xrightarrow{19\ \text{s}}\ ^{135}\text{I} \xrightarrow{6.58\ \text{h}}\ ^{135}\text{Xe} \xrightarrow{9.14\ \text{h}}\ ^{135}\text{Cs}
$$

and it is removed by decay or by absorbing a neutron (burnout). The balance equations are

$$
\frac{dI}{dt} = \gamma_I \Sigma_f \phi - \lambda_I I, \qquad
\frac{dX}{dt} = \gamma_X \Sigma_f \phi + \lambda_I I - \lambda_X X - \sigma_X \phi X
$$

- $$I, X$$: iodine and xenon number densities [1/cm³]; $$\phi$$: thermal flux [n/(cm²·s)]
- $$\Sigma_f$$: macroscopic fission cross section [1/cm]; $$\sigma_X$$: Xe-135 microscopic absorption cross section [cm²]
- $$\gamma_I \approx 0.064$$, $$\gamma_X \approx 0.003$$: fission yields for U-235 (most xenon comes through the iodine chain); $$\lambda$$: decay constants [1/s]

At equilibrium,

$$
X_{eq} = \frac{(\gamma_I + \gamma_X)\Sigma_f \phi}{\lambda_X + \sigma_X \phi}
$$

which saturates at high flux. In a large thermal power reactor at full power, equilibrium xenon costs roughly 2.5–3%
$$\Delta k/k$$, several dollars.

**After shutdown** burnout stops but the iodine inventory keeps decaying into xenon, so xenon rises, peaks about 10–11
hours later, then decays away over a couple of days. If the excess reactivity available is smaller than the peak xenon
worth, the reactor cannot be restarted until the xenon decays (**xenon dead time**). In physically large cores, xenon
can also drive slow spatial power oscillations between regions with periods of many hours.

**Samarium-149** (from Pm-149, half-life about 53 h; absorption cross section about $$4\times10^{4}$$ b) is stable, so it
builds to an equilibrium that is independent of flux level and does not decay away after shutdown.

### Intuition and common mistakes

- **ρ is not k − 1.** For $$k$$ near 1 they are close, but use $$\rho = (k-1)/k$$, especially for subcritical states
  ($$k = 0.95$$ is $$\rho = -0.0526$$, not −0.05).
- **Dollars depend on the core.** A dollar of reactivity is $$\beta_{eff}$$ of that particular core; a Pu-fueled core
  has a much smaller dollar than a fresh U-235 core.
- **The prompt jump is not the period.** A positive step causes a quick small rise, then the slow exponential. Both
  appear on a power trace.
- **Period vs doubling time vs SUR:** three ways of saying the same thing; check which one a procedure or instrument
  uses.
- **Xenon follows power history.** Its effect lags hours behind power changes, so the reactivity needed to hold power
  after a power reduction rises for hours before it falls.

### Worked examples

**Example 1: Binding energy.** Find the binding energy per nucleon of He-4 ($$M = 4.002\,603$$ u) and U-235
($$M = 235.043\,930$$ u).

$$
B_{He} = \left[2(1.007\,825) + 2(1.008\,665) - 4.002\,603\right](931.494) = (0.030\,387)(931.494) = 28.3\ \text{MeV}
\;\Rightarrow\; 7.07\ \text{MeV/nucleon}
$$

$$
B_{U} = \left[92(1.007\,825) + 143(1.008\,665) - 235.043\,930\right](931.494) = 1784\ \text{MeV}
\;\Rightarrow\; 7.59\ \text{MeV/nucleon}
$$

Medium-mass fission products sit near 8.4–8.5 MeV/nucleon, so splitting 236 nucleons gains roughly
$$236 \times 0.9 \approx 200$$ MeV, consistent with the measured energy per fission.

**Example 2: Fission rate and fuel burn.** At about 200 MeV per fission, how many fissions per second produce 1 W, and
how much U-235 is fissioned per megawatt-day?

$$
\frac{1\ \text{J/s}}{(200)(1.602\times10^{-13}\ \text{J})} = 3.12\times10^{10}\ \text{fissions/s per watt}
$$

$$
1\ \text{MWd} = 8.64\times10^{10}\ \text{J} \Rightarrow \frac{(8.64\times10^{10})(3.12\times10^{10})}{6.022\times10^{23}}(235.04\ \text{g/mol}) = 1.05\ \text{g}
$$

About one gram of U-235 fissioned per MW-day. Since about 15% of thermal absorptions in U-235 are captures rather than
fissions (capture-to-fission ratio about 0.17), roughly 1.23 g is consumed.

**Example 3: Reactivity units.** Convert $$k_{eff} = 1.002$$ and $$k_{eff} = 0.98$$ to reactivity, pcm and dollars
($$\beta_{eff} = 0.0065$$).

$$
k = 1.002:\quad \rho = \frac{0.002}{1.002} = 0.001\,996 = 200\ \text{pcm} = \frac{0.001\,996}{0.0065} = \$0.31\ (31\ \text{cents})
$$

$$
k = 0.98:\quad \rho = \frac{-0.02}{0.98} = -0.0204 = -2041\ \text{pcm} = -\$3.14
$$

**Example 4: Step insertion.** A critical reactor at 100 W receives a step of $$\rho = +0.0010$$ (15.4 cents),
$$\beta_{eff} = 0.0065$$, $$\Lambda = 10^{-4}$$ s. Estimate the prompt jump, the stable period, the startup rate and the
time to reach 1 kW.

Prompt jump:

$$
\frac{P_1}{P_0} = \frac{0.0065}{0.0065 - 0.0010} = 1.18 \;\Rightarrow\; P_1 \approx 118\ \text{W}
$$

One-group period estimate with $$\lambda = 0.0767\ \text{s}^{-1}$$:

$$
\tau \approx \frac{0.0065 - 0.0010}{(0.0767)(0.0010)} = 72\ \text{s}
$$

Solving the six-group inhour equation numerically with the group data above gives $$\tau = 55$$ s; the one-group
model is only a rough guide once $$\rho$$ exceeds about 10% of $$\beta$$. Using the six-group value:

$$
\text{SUR} = \frac{26.06}{55} = 0.47\ \text{dpm}, \qquad T_2 = 55 \ln 2 = 38\ \text{s}, \qquad t_{100\ \text{W} \to 1\ \text{kW}} \approx 55 \ln 10 = 127\ \text{s}
$$

(The last figure ignores the small prompt jump, which shortens it slightly.) For comparison, without delayed neutrons
the same insertion would give $$\tau = \Lambda/\rho = 0.1$$ s.

**Example 5: Where xenon burnout matters.** At what thermal flux does neutron absorption remove Xe-135 as fast as decay
does?

$$
\lambda_X = \frac{\ln 2}{(9.14)(3600)} = 2.11\times10^{-5}\ \text{s}^{-1}, \qquad
\phi = \frac{\lambda_X}{\sigma_X} = \frac{2.11\times10^{-5}}{2.65\times10^{-18}\ \text{cm}^2} = 7.9\times10^{12}\ \text{n/(cm}^2\text{s)}
$$

Power reactor fluxes are around $$10^{14}$$, where burnout is about 13 times faster than decay. That is why xenon
worth nearly saturates at high power and why the post-shutdown peak is so pronounced: suddenly the dominant removal
path vanishes. Integrating the balance equations from equilibrium at $$10^{14}$$ with zero flux after shutdown, the
xenon concentration peaks about 10 hours later at roughly 4.5 times its equilibrium value.

**Example 6: D-T fusion Q-value.** With $$M(^2\text{H}) = 2.014\,102$$ u, $$M(^3\text{H}) = 3.016\,049$$ u:

$$
Q = \left[2.014\,102 + 3.016\,049 - 4.002\,603 - 1.008\,665\right](931.494) = 17.6\ \text{MeV}
$$

Momentum conservation splits it inversely with mass: the neutron gets $$17.6 \times 4.0026/5.0113 = 14.0$$ MeV and the
alpha 3.5 MeV. (This is usually rounded to 14.1 MeV; the reacting ions' own kinetic energy, a few tens of keV in a
plasma, shifts it slightly.)

### Related pages

- [8.21 Lecture 19 nuclear overview](/821L19/)
- [Thermodynamics Fundamentals](/physics_thermo/)
- [Electromagnetic Spectrum](/physics_em_spectrum/): gamma rays and Cherenkov light
- [Physics Glossary](/physicsglossary/)

### Sources for the reference values

- Delayed neutron groups and fractions (U-235, Pu-239, U-233), xenon and samarium data (cross sections, half-lives,
  fission yields, the post-shutdown peak near 10 hours): U.S. DOE Fundamentals Handbook, *Nuclear Physics and Reactor
  Theory*, Vol. 2 ([DOE-HDBK-1019/2-93, OSTI](https://www.osti.gov/biblio/10144945)), which uses Keepin's six-group data.
- Half-lives of I-135 (6.58 h) and Xe-135 (9.14 h): NNDC/ENSDF evaluated data, as summarized on
  [Wikipedia's Xenon-135 page](https://en.wikipedia.org/wiki/Xenon-135). The DOE handbook rounds these to 6.57 h and 9.10 h.
- Decay heat of about 6.5% of prior power at shutdown, about 1.5% after an hour:
  [Decay heat](https://en.wikipedia.org/wiki/Decay_heat).
- η ≈ 2.07–2.08 for thermal U-235: measured values summarized in the Stehn–Divadeenam–Holden evaluation and ANS
  *Nuclear Science and Engineering* measurements.
- D-T triple product of about 3×10²¹ keV·s/m³ (minimum near 14 keV): [Lawson criterion](https://en.wikipedia.org/wiki/Lawson_criterion).
- Equilibrium xenon worth of roughly 2.5–3% Δk/k is my own estimate from the balance equations above at a flux of
  $$10^{14}$$ n/(cm²·s). The DOE handbook gives the related context that excess reactivity is usually under 10% Δk/k.

[← Physics contents](/physics_toc/)
