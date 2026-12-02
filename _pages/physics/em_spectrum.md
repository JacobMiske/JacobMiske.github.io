---
layout: page
title: Electromagnetic Spectrum
permalink: /physics_em_spectrum/
description: Photon energy, wavelength and frequency across the EM spectrum, blackbody radiation, UV-Vis spectroscopy and ionizing radiation with worked examples.
mathjax: true
---

Radio waves, visible light and gamma rays are the same phenomenon, an electromagnetic wave (see
[Electromagnetism](/physics_em/)), differing only in frequency. What changes across the spectrum is how the radiation
interacts with matter, and that is set by the energy of a single photon.

### Key relations

$$
c = \lambda f, \qquad E = h f = \frac{h c}{\lambda}, \qquad p = \frac{h}{\lambda}
$$

- $$c = 2.998\times10^{8}$$ m/s: speed of light in vacuum
- $$\lambda$$: wavelength [m]; $$f$$: frequency [Hz]
- $$h = 6.626\times10^{-34}$$ J·s $$= 4.136\times10^{-15}$$ eV·s: Planck constant
- $$E$$: photon energy [J or eV]; $$p$$: photon momentum [kg·m/s]

A handy shortcut: $$hc = 1239.84$$ eV·nm, so $$E\,[\text{eV}] \approx 1240 / \lambda\,[\text{nm}]$$.

In a medium of refractive index $$n$$, light travels at $$c/n$$ and its wavelength shrinks by $$n$$; its frequency (and
photon energy) do not change.

### The spectrum by band

Boundaries are conventions and vary between sources; the energy column is what matters physically.

| Band | Wavelength | Photon energy | Typical interaction / use |
|---|---|---|---|
| Radio | above ~1 m | below ~1 µeV | Antennas, broadcast, MRI |
| Microwave | 1 mm – 1 m | ~1 µeV – 1 meV | Molecular rotation; radar, Wi-Fi, ovens |
| Infrared | 700 nm – 1 mm | ~1 meV – 1.7 eV | Molecular vibration; thermal imaging |
| Visible | ~380 – 700 nm | 1.8 – 3.3 eV | Valence electron transitions; vision |
| Ultraviolet | 10 – 400 nm | 3.1 – 124 eV | Electronic transitions, bond breaking |
| X-ray | ~0.01 – 10 nm | ~0.1 – 100 keV | Inner-shell electrons; imaging, diffraction |
| Gamma | below ~0.01 nm | above ~100 keV | Nuclear transitions; radiography, sterilization |

X-rays and gamma rays overlap in energy; strictly, the name says where the photon came from (electron transitions or
bremsstrahlung versus nuclear de-excitation), not how energetic it is.

Ultraviolet is subdivided as UV-A (315–400 nm), UV-B (280–315 nm) and UV-C (100–280 nm). Below about 200 nm, oxygen
absorbs strongly, so that region is called vacuum UV.

### Blackbody radiation

Every object emits thermal radiation. An ideal blackbody's spectrum peaks at the wavelength given by **Wien's
displacement law**, and its total emitted power per area follows the **Stefan-Boltzmann law**:

$$
\lambda_{max} = \frac{b}{T}, \qquad \frac{P}{A} = \sigma T^4
$$

- $$b = 2.898\times10^{-3}$$ m·K: Wien's constant
- $$\sigma = 5.670\times10^{-8}$$ W/(m²·K⁴); $$T$$: absolute temperature [K]

Real surfaces emit $$\epsilon\sigma T^4$$ with emissivity $$\epsilon < 1$$ (see [Thermodynamics](/physics_thermo/)).

### UV-Vis spectroscopy

UV-Vis spectrophotometers shine light from roughly 190 to 1100 nm through a sample and record how much is absorbed at
each wavelength. Absorption bands come from electrons being promoted to higher energy orbitals: conjugated π systems,
aromatic rings and transition-metal complexes absorb strongly. The more extended the conjugation, the lower the
transition energy and the longer the absorbed wavelength, which is why many dyes are colored. A solution looks the
*complementary* color of what it absorbs: absorbing near 450 nm (blue) makes it look yellow-orange.

The measurement is quantified with the [Beer-Lambert law](/beerlambert/):

$$
A = \log_{10}\frac{I_0}{I} = \varepsilon\, c\, L, \qquad T = \frac{I}{I_0} = 10^{-A}
$$

- $$A$$: absorbance [dimensionless]; $$T$$: transmittance; $$\varepsilon$$: molar absorptivity [L/(mol·cm)];
  $$c$$: concentration [mol/L]; $$L$$: path length [cm], usually a 1 cm cuvette

Practical notes: absorbance is most accurate between about 0.1 and 1.0; quartz cuvettes are needed below about 300 nm
because glass and most plastics absorb UV; and always measure a solvent blank.

### Ionizing radiation

Photons above roughly 10 eV (shorter than about 120 nm, the far UV) can ionize atoms and molecules directly; hydrogen's
ionization energy is 13.6 eV (91.2 nm). Typical chemical bonds are a few eV (a C–C single bond is about 3.6 eV), which
is why UV-B and UV-C damage DNA and polymers even though they are not ionizing in the strict sense.

At gamma energies, photons interact with matter through three main processes: the **photoelectric effect** (dominant at
low energy and high atomic number), **Compton scattering** (dominant from roughly 100 keV to a few MeV in light
materials), and **pair production** (above the 1.022 MeV threshold, growing with energy). Narrow-beam attenuation is
exponential, $$I = I_0 e^{-\mu x}$$, the same form as Beer-Lambert.

**Cherenkov radiation** is the blue glow of a water-cooled reactor pool. A charged particle moving faster than the local
speed of light $$c/n$$ emits light in a cone, the optical analog of a sonic boom. The threshold condition is
$$v > c/n$$.

### Intuition and common mistakes

- **Energy goes inversely with wavelength.** Halve the wavelength, double the photon energy.
- **Intensity is not photon energy.** A bright red laser cannot do what a single UV photon can (photoelectric effect);
  a more intense beam just has more photons of the same energy.
- **Wavelength in a medium is shorter**, but spectroscopic tables quote vacuum (or sometimes air) wavelengths.
- **Absorbance is base 10, attenuation coefficients are base e.** A = 1 means 10% transmission;
  $$\mu x = 1$$ means 36.8%.

### Worked examples

**Example 1: Photon energies.** Find the photon energy of green light at 550 nm, a germicidal mercury lamp line at
254 nm, and the 662 keV gamma ray from Cs-137 expressed as a wavelength.

$$
E_{550} = \frac{1239.84}{550} = 2.25\ \text{eV}, \qquad E_{254} = \frac{1239.84}{254} = 4.88\ \text{eV}
$$

$$
\lambda_{662\ \text{keV}} = \frac{1239.84\ \text{eV·nm}}{662\,000\ \text{eV}} = 1.87\times10^{-3}\ \text{nm} = 1.87\ \text{pm}
$$

The 254 nm photon carries more energy than a C–C bond (about 3.6 eV); the green photon does not.

**Example 2: Wien's law.** Where do the Sun (5772 K) and a person (310 K) emit most strongly? For contrast, what is the
wavelength of a 2.45 GHz microwave oven's radiation?

$$
\lambda_{Sun} = \frac{2.898\times10^{-3}}{5772} = 502\ \text{nm}, \qquad \lambda_{body} = \frac{2.898\times10^{-3}}{310} = 9.35\ \mu\text{m}
$$

$$
\lambda_{oven} = \frac{2.998\times10^{8}}{2.45\times10^{9}} = 12.2\ \text{cm}
$$

Sunlight peaks in the visible; people glow in the thermal infrared, which is the band thermal cameras image (8–14 µm).

**Example 3: UV-Vis concentration.** A dye with $$\varepsilon = 15\,000$$ L/(mol·cm) at its absorption peak is measured
in a 1 cm cuvette at $$c = 2.0\times10^{-5}$$ mol/L. Find the absorbance and fraction of light transmitted.

$$
A = (15\,000)(2.0\times10^{-5})(1) = 0.30, \qquad T = 10^{-0.30} = 0.50
$$

Half the light gets through. Inverting, a measured absorbance gives the concentration directly: $$c = A/(\varepsilon L)$$.

**Example 4: Cherenkov threshold in water.** What minimum kinetic energy must an electron have to emit Cherenkov light
in water ($$n = 1.33$$)?

$$
\beta > \frac{1}{n} = 0.752, \qquad \gamma = \frac{1}{\sqrt{1 - 1/n^2}} = 1.517
$$

$$
KE = (\gamma - 1) m_e c^2 = (0.517)(0.511\ \text{MeV}) = 0.264\ \text{MeV}
$$

Beta particles and Compton electrons from fission products and core gammas easily exceed this, which is why the pool
glows when the reactor is at power.

### Related pages

- [Beer-Lambert Law](/beerlambert/)
- [Electromagnetism Basics](/physics_em/)
- [Nuclear Fission, Fusion and Reactivity](/physics_nuclear/)
- [Physics Glossary](/physicsglossary/): hyperspectral imaging, spectroscopy, spectrometry

[← Physics contents](/physics_toc/)
