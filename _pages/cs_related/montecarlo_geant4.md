---
layout: page
title: Monte Carlo Particle Transport and Geant4
permalink: /montecarlo_geant4/
description: How Monte Carlo radiation transport works, demonstrated with small Python simulations, and a map of the core Geant4 concepts for engineers starting out.
mathjax: true
---

Monte Carlo transport answers questions like "how much of this gamma beam gets through 5 cm of lead?" or "what
spectrum does my detector see?" by simulating particles one at a time and tallying what happens to them. This page
builds the idea up from a few lines of Python, then maps those pieces onto the vocabulary of
[Geant4](https://geant4.web.cern.ch/), the C++ toolkit from CERN that does this at full physical fidelity.

I worked on [Grasshopper](/research/grasshopper/), a Geant4 front end that lets you describe a simulation in a GDML
geometry file instead of writing C++. The concepts below are what Grasshopper is configuring for you under the hood.

**Contents:** [Core idea](#the-core-idea-sample-the-physics) · [Slab transmission](#example-1-uncollimated-slab-transmission) ·
[Scattering](#example-2-adding-scattering) · [Statistics](#statistics-how-many-histories-are-enough) ·
[Geant4 concepts](#geant4-concepts) · [Pitfalls](#common-pitfalls)

## The core idea: sample the physics

A particle moving through a material interacts with probability $$\mu$$ per unit length, where $$\mu$$ is the linear
attenuation coefficient. The distance to the next interaction is exponentially distributed:

$$
p(s) = \mu\, e^{-\mu s}, \qquad s = -\frac{\ln \xi}{\mu}, \quad \xi \sim U(0,1]
$$

The right-hand formula is **inverse-transform sampling**: feed a uniform random number through the inverse of the
cumulative distribution and you get a sample from the distribution you want. Every Monte Carlo transport code, Geant4
included, is built from steps like this: sample a distance, move, sample which interaction happens, sample its
outcome, repeat until the particle is absorbed or leaves the geometry.

## Example 1: uncollimated slab transmission

With absorption only, the fraction of particles crossing a slab of thickness $$x$$ without interacting should equal the
Beer–Lambert result $$e^{-\mu x}$$. That makes a good first check on any MC code.

```python
import numpy as np

rng = np.random.default_rng(2024)
mu = 0.8          # 1/cm, linear attenuation coefficient
x = 2.0           # cm, slab thickness
N = 1_000_000     # number of histories

# Distance to first interaction for every particle, sampled at once
s = -np.log(1.0 - rng.random(N)) / mu      # 1 - U avoids log(0)
transmitted = np.count_nonzero(s > x)

p_hat = transmitted / N
sigma = np.sqrt(p_hat * (1 - p_hat) / N)   # binomial standard error
print(f"MC:       {p_hat:.5f} +/- {sigma:.5f}")
print(f"analytic: {np.exp(-mu * x):.5f}")
```

## Example 2: adding scattering

Real particles often scatter rather than being absorbed. Here each interaction is a scatter with probability
`albedo` (isotropic, no energy loss, a deliberately crude model) and an absorption otherwise. Particles now take random
walks, and some that scatter still make it through, so transmission rises above the uncollided value. That excess is
the reason shielding calculations include a *buildup factor*.

```python
import numpy as np

def slab_transport(mu, x, albedo, n, rng):
    """1D-slab random walk. Returns fractions (transmitted, reflected, absorbed)."""
    trans = refl = absorbed = 0
    for _ in range(n):
        z, cos_theta = 0.0, 1.0                # start on the front face, heading in
        while True:
            s = -np.log(1.0 - rng.random()) / mu
            z += s * cos_theta
            if z >= x:
                trans += 1; break
            if z < 0:
                refl += 1; break
            if rng.random() > albedo:          # absorbed
                absorbed += 1; break
            cos_theta = 2.0 * rng.random() - 1.0   # isotropic new direction
    return trans / n, refl / n, absorbed / n

rng = np.random.default_rng(7)
mu, x, n = 0.8, 2.0, 100_000
for albedo in (0.0, 0.5, 0.9):
    t, r, a = slab_transport(mu, x, albedo, n, rng)
    print(f"albedo {albedo:.1f}: T={t:.4f}  R={r:.4f}  A={a:.4f}  (uncollided {np.exp(-mu*x):.4f})")
```

Geant4 does the same thing with real cross-sections: it knows, for a 662 keV photon in lead, the relative
probabilities of photoelectric absorption, Compton scattering and pair production, and the angular and energy
distributions of each.

## Statistics: how many histories are enough?

A tally estimated from $$N$$ independent histories has a relative error that shrinks like $$1/\sqrt{N}$$. To halve the
error you need four times as many histories. Rare events, like deep penetration through thick shields, need either
huge $$N$$ or variance-reduction techniques.

```python
import numpy as np

mu, x = 0.8, 6.0                     # thicker slab: transmission ~ 0.8 %
true = np.exp(-mu * x)
rng = np.random.default_rng(0)
for N in (1_000, 10_000, 100_000, 1_000_000):
    s = -np.log(1.0 - rng.random(N)) / mu
    p = np.count_nonzero(s > x) / N
    rel = np.sqrt((1 - p) / (p * N)) if p > 0 else np.inf
    print(f"N={N:>9,}  estimate={p:.5f}  rel. error={rel:6.1%}  true={true:.5f}")
```

A good habit: always report the statistical uncertainty next to a Monte Carlo result, and run with a few different
random seeds to confirm the answers agree within that uncertainty.

## Geant4 concepts

Geant4 is a C++ library, not a program. You write (or generate, as Grasshopper does) a small application that tells it
four things: what the world looks like, what physics to use, what particles to fire, and what to record.

| Concept | What it is | Analogy to the Python above |
|---|---|---|
| **Run** | A batch of events with fixed geometry and physics (`/run/beamOn 100000`) | One call to `slab_transport` |
| **Event** | One primary particle (or a few) and everything it produces | One iteration of the outer `for` loop |
| **Track** | One particle's history, including secondaries it creates | One random walk |
| **Step** | Movement between two points: to the next interaction or the next volume boundary | One `z += s * cos_theta` |
| **Detector construction** | Materials, shapes (*solids*), and their placement (*logical* and *physical volumes*) | `x`, `mu` |
| **Physics list** | Which particles and interaction models are active, e.g. `FTFP_BERT`, `QGSP_BIC_HP`, `Shielding` | the absorb/scatter rule |
| **Primary generator** | The source: particle type, energy, position, direction (often via the General Particle Source, GPS) | starting `z` and direction |
| **User actions** | Hooks called at the start/end of each run, event, track and step, where you tally results | the `trans += 1` counters |
| **Sensitive detector** | A volume flagged to record *hits* (energy deposits) automatically | |
| **Production cut** | A range threshold below which secondaries aren't created as separate tracks; their energy is deposited locally | |

### The application skeleton

A minimal Geant4 `main()` looks roughly like this. It is shown for orientation and needs a Geant4 installation and
your own `DetectorConstruction` and `ActionInitialization` classes to compile. Class names follow Geant4 11.

```cpp
#include "G4RunManagerFactory.hh"
#include "G4UImanager.hh"
#include "FTFP_BERT.hh"
#include "DetectorConstruction.hh"     // your geometry and materials
#include "ActionInitialization.hh"     // your primary generator and user actions

int main(int argc, char** argv) {
    auto* runManager = G4RunManagerFactory::CreateRunManager();
    runManager->SetUserInitialization(new DetectorConstruction());
    runManager->SetUserInitialization(new FTFP_BERT());          // reference physics list
    runManager->SetUserInitialization(new ActionInitialization());
    runManager->Initialize();

    // Run a macro file passed on the command line, e.g. ./app run.mac
    G4UImanager::GetUIpointer()->ApplyCommand("/control/execute " + G4String(argv[1]));

    delete runManager;    // Geant4 owns and deletes the objects registered above
    return 0;
}
```

The geometry can instead come from a **GDML** file (an XML format for geometry), which is the approach Grasshopper
takes so that users never touch C++. A trimmed example of what that looks like, a lead slab in an air world:

```xml
<materials>
  <!-- Built-in NIST materials such as G4_Pb and G4_AIR can also be referenced by name -->
</materials>
<solids>
  <box name="WorldBox" x="100" y="100" z="100" lunit="cm"/>
  <box name="SlabBox"  x="50"  y="50"  z="2"   lunit="cm"/>
</solids>
<structure>
  <volume name="Slab">
    <materialref ref="G4_Pb"/>
    <solidref ref="SlabBox"/>
  </volume>
  <volume name="World">
    <materialref ref="G4_AIR"/>
    <solidref ref="WorldBox"/>
    <physvol>
      <volumeref ref="Slab"/>
      <position name="SlabPos" x="0" y="0" z="0" unit="cm"/>
    </physvol>
  </volume>
</structure>
```

Run-time settings go in a **macro**, a text file of UI commands:

```text
# run.mac  (assumes your primary generator uses G4GeneralParticleSource)
/gps/particle gamma
/gps/energy 662 keV
/gps/position 0 0 -40 cm
/gps/direction 0 0 1
/run/beamOn 100000
```

### Units

Geant4 has an internal unit system: lengths in mm, energies in MeV, time in ns. Always multiply literals by a unit
constant (`2.0*cm`, `662*keV`) and divide when printing (`edep/keV`). A bare number is interpreted in internal units,
which is a classic source of factor-of-ten errors.

## Common pitfalls

- **Validating nothing.** Before trusting a complex geometry, reproduce a case with a known answer (a bare slab
  against Beer–Lambert, or a published benchmark). Grasshopper's benchmarking work was exactly this kind of check.
- **Overlapping volumes.** Daughter volumes that overlap each other or stick out of their mother volume give silently
  wrong results. Run Geant4's overlap check (`/geometry/test/run`) on every new geometry.
- **The wrong physics list.** Low-energy neutrons need a high-precision (`_HP`) list; the default lists are tuned for
  high-energy physics. Pick a list that matches your particles and energies.
- **Production cuts too coarse for the detector.** If your sensitive volume is thinner than the cut range, secondaries
  that should escape will deposit locally instead.
- **Reusing seeds.** Two runs with the same seed give the same "independent" result. Set seeds explicitly and record
  them with each output file.
- **Ignoring statistical error.** A spectrum bin with 4 counts has 50 % uncertainty. Report and plot error bars.
- **Unit mistakes.** See above: always attach units in Geant4 code.

Further reading: the [Grasshopper documentation](https://grasshopper.readthedocs.io/en/latest/), the Geant4
*Book for Application Developers*, and [C++ essentials](/cpp_essentials/) for the language background.

[← Code](/cs/)
