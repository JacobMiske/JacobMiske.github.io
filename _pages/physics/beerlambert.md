---
layout: page
title: Beer-Lambert Law
permalink: /beerlambert/
description: The Beer-Lambert law relating absorbance to concentration and path length, with its limits and a worked example.
mathjax: true
---

The Beer-Lambert law relates how much light a sample absorbs to how much of the absorbing species it contains. It is
the working equation behind UV-Vis spectrophotometry (see [Electromagnetic Spectrum](/physics_em_spectrum/)).

### The law

$$
A = \log_{10}\left(\frac{I_0}{I}\right) = \varepsilon\, c\, L
$$

- $$A$$: absorbance, dimensionless (often labeled "AU", absorbance units)
- $$I_0$$: incident intensity; $$I$$: transmitted intensity (same units, so only their ratio matters)
- $$\varepsilon$$: molar absorptivity (molar extinction coefficient) [L mol⁻¹ cm⁻¹]
- $$c$$: concentration of the absorbing species [mol/L]
- $$L$$: optical path length through the sample [cm]

The molar absorptivity is a property of the molecule at a given wavelength, in a given solvent, at a given temperature.
Transmittance is $$T = I/I_0 = 10^{-A}$$. With several absorbing species, absorbances add:
$$A = L \sum_i \varepsilon_i c_i$$.

### Where it comes from

Each thin slice $$dx$$ of sample absorbs the same *fraction* of the light reaching it, proportional to the number of
absorbers in the slice: $$dI/I = -k\, c\, dx$$. Integrating gives exponential attenuation
$$I = I_0 e^{-k c L}$$; converting the natural log to base 10 gives the law above, with $$\varepsilon = k/\ln 10$$.

### Use in spectrophotometers

A spectrophotometer measures $$I$$ across a range of wavelengths and compares it to a blank (solvent only) to get
$$I_0$$, producing an absorbance spectrum. Picking the wavelength of peak absorbance and building a calibration line of
$$A$$ versus known concentrations lets you read unknown concentrations off the line.

### Limits and common mistakes

- **Linearity breaks down** at high concentration (molecular interactions, refractive index changes) and at high
  absorbance (stray light dominates). Keep $$A$$ between roughly 0.1 and 1.0, diluting if needed.
- **Scattering looks like absorption.** Turbid samples or bubbles raise apparent absorbance.
- **Use a matching blank** and the right cuvette material (quartz below about 300 nm).
- **Base 10 vs base e:** absorbance uses log base 10; attenuation coefficients in radiation shielding use base e.

### Worked example

A protein solution in a 1 cm cuvette reads $$A = 0.45$$ at 280 nm, where $$\varepsilon = 43\,800$$ L mol⁻¹ cm⁻¹. Find
the concentration and the fraction of light transmitted.

$$
c = \frac{A}{\varepsilon L} = \frac{0.45}{(43\,800)(1)} = 1.03\times10^{-5}\ \text{mol/L} = 10.3\ \mu\text{M}
$$

$$
T = 10^{-0.45} = 0.355
$$

About 35% of the light reaches the detector.

[← Physics contents](/physics_toc/)
