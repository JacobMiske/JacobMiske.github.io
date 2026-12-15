---
layout: page
title: Thermal Stress, Pressure Vessels and Torsion
permalink: /fe_thermal_stress_vessels/
description: My FE review notes on thermal stress, thin- and thick-walled pressure vessels, and torsion of shafts and thin-walled tubes.
mathjax: true
---

My review notes on three mechanics-of-materials topics that come up in both the
Mechanics of Materials and Mechanical Design areas of the FE Mechanical exam. The broader
topic page is [Statics and Mechanics of Materials](/fe_statics_mechmat/).

### Thermal Stress

If an object changes temperature, its length, area and volume change.
The coefficient of thermal expansion $$\alpha$$ (1/°C or 1/K) sets the size of this change:

$$ \delta_{th} = \alpha L (T - T_0) $$

Dividing by the original length gives the thermal strain:

$$ \varepsilon_{th} = \frac{\delta_{th}}{L} = \alpha (T - T_0) $$

A freely expanding body has thermal strain but **no** thermal stress. Stress appears only
when the expansion is restrained. For a bar fully fixed between rigid walls, the total strain is
zero, so the mechanical strain must cancel the thermal strain, and Hooke's law gives

$$ \sigma_{th} = -E\,\alpha\,(T - T_0) $$

(compressive on heating). If the walls allow a gap $$g$$ before contact, only the part of the
free expansion beyond $$g$$ produces stress: $$\sigma = -E(\alpha L\Delta T - g)/L$$ once
$$\alpha L \Delta T > g$$.

### Thin-Walled Tanks

Tanks under internal pressure experience circumferential (hoop), longitudinal (axial) and
radial stresses. If the wall thickness $$t$$ is small compared with the radius, the radial
stress is negligible and the other two are nearly uniform through the wall:

$$ \frac{t}{r} < 0.1 \;\; \text{(thin-walled)} $$

#### Hoop Stress

Cut the cylinder lengthwise along a diameter. The pressure force on the projected area
$$p(2r)L$$ is balanced by the wall force on two cut edges $$2\sigma_h t L$$, so

$$ \sigma_h = \frac{p\,r}{t} $$

#### Axial Stress

Cut the cylinder across its axis. The pressure on the end cap $$p\pi r^2$$ is balanced by
the wall force $$\sigma_a (2\pi r t)$$, so

$$ \sigma_a = \frac{p\,r}{2t} $$

#### Principal Stresses in Tanks

There is no shear on the hoop and axial planes, so these are the principal stresses:
$$\sigma_1 = \sigma_h$$, $$\sigma_2 = \sigma_a$$, and $$\sigma_3 \approx 0$$ (radial). The
in-plane maximum shear is $$(\sigma_1 - \sigma_2)/2 = pr/(4t)$$, but the absolute maximum
shear stress (using $$\sigma_3 = 0$$) is $$\sigma_1/2 = pr/(2t)$$.

#### Thin-Walled Spherical Tanks

By symmetry every direction in the wall is the same, and a cut through any great circle gives

$$ \sigma = \frac{p\,r}{2t} $$

For the same radius and pressure, a sphere needs only half the wall thickness of a cylinder.

### Thick-Walled Pressure Vessels

When $$t/r$$ is not small, stresses vary through the wall (Lamé solution). For a cylinder with
inner radius $$r_i$$, outer radius $$r_o$$ and only internal pressure $$p_i$$, the critical point is
the inner surface:

$$ \sigma_{t}(r_i) = p_i\,\frac{r_o^2 + r_i^2}{r_o^2 - r_i^2}, \qquad \sigma_{r}(r_i) = -p_i $$

The tangential stress is tensile and largest at the bore. The handbook gives the general
expressions including external pressure.

### Torsional Stress

#### Shafts

For a circular shaft (solid or hollow) in the elastic range, shear stress varies linearly
with radius:

$$ \tau = \frac{T\,r}{J}, \qquad \phi = \frac{T L}{G J} $$

with $$J = \pi d^4/32$$ (solid) or $$J = \pi(d_o^4 - d_i^4)/32$$ (hollow) and $$\phi$$ in radians.
Power transmitted is $$P = T\omega$$.

#### Hollow, Thin-Walled Shells

For a closed thin-walled tube of any cross-section shape, the **shear flow** $$q = \tau t$$ is
constant around the wall:

$$ q = \frac{T}{2 A_m}, \qquad \tau = \frac{T}{2 A_m t} $$

where $$A_m$$ is the area enclosed by the wall's **centerline** (not the material area). The
largest shear stress is where the wall is thinnest.

### Worked Examples

#### Example 1: Restrained aluminum bar

An aluminum bar (E = 70 GPa, α = 23 × 10⁻⁶ /°C) 1 m long is fixed between rigid walls at 20 °C.
What is the stress at 80 °C?

<details markdown="1">
<summary>Solution</summary>

$$ \sigma = -E\alpha\Delta T = -(70{,}000)(23\times10^{-6})(60) = -96.6\ \text{MPa} $$

That is 96.6 MPa in compression. The free expansion would have been
$$\alpha L \Delta T = 1.38$$ mm.

</details>

#### Example 2: Thick-walled cylinder

A cylinder has an inner radius of 50 mm and an outer radius of 100 mm, with an internal pressure of
50 MPa. Find the maximum tangential stress and compare it with the thin-wall estimate.

<details markdown="1">
<summary>Solution</summary>

$$ \sigma_t(r_i) = 50\,\frac{100^2 + 50^2}{100^2 - 50^2} = 50\,\frac{12{,}500}{7{,}500} = 83.3\ \text{MPa} $$

The thin-wall formula with mean radius 75 mm and t = 50 mm gives $$pr/t = 75$$ MPa. That
underestimates the peak by about 10%, which is why thin-wall theory is restricted to small $$t/r$$.

</details>

#### Example 3: Square tube in torsion

A closed square tube has a 100 mm centerline side length and a 3 mm wall. It carries a torque of
2 kN·m. Find the shear stress in the wall.

<details markdown="1">
<summary>Solution</summary>

$$ A_m = (0.1)^2 = 0.01\ \text{m}^2, \qquad \tau = \frac{T}{2 A_m t} = \frac{2000}{2(0.01)(0.003)} = 33.3\ \text{MPa} $$

</details>

---

[← FE Resources](/fe_toc/)
