---
layout: page
title: Electromagnetism Basics
permalink: /physics_em/
description: Electric and magnetic fields, Coulomb, Gauss, Ampère and Faraday laws, the Lorentz force and Maxwell's equations with worked examples.
mathjax: true
---

Classical electromagnetism describes how charges create electric and magnetic fields and how those fields push on
charges. Everything on the [Circuits](/physics_circuits/) page and the [EM spectrum](/physics_em_spectrum/) page follows
from the four Maxwell equations at the bottom of this page.

### Constants

- Elementary charge $$e = 1.602\,176\,634\times10^{-19}$$ C (exact)
- Vacuum permittivity $$\varepsilon_0 = 8.854\times10^{-12}$$ F/m
- Vacuum permeability $$\mu_0 = 1.2566\times10^{-6}$$ N/A² (very nearly $$4\pi\times10^{-7}$$)
- Coulomb constant $$k = 1/(4\pi\varepsilon_0) = 8.988\times10^{9}$$ N·m²/C²
- Speed of light $$c = 1/\sqrt{\mu_0\varepsilon_0} = 299\,792\,458$$ m/s (exact)

### Electric fields

**Coulomb's law** for point charges $$q_1, q_2$$ [C] separated by $$r$$ [m]:

$$
F = k \frac{q_1 q_2}{r^2}
$$

The electric field is force per unit charge, $$\vec{E} = \vec{F}/q$$ [N/C = V/m], and is related to the electric
potential $$V$$ [V] by $$\vec{E} = -\nabla V$$. For a uniform field between plates a distance $$d$$ apart,
$$E = V/d$$.

**Gauss's law:** the electric flux out of any closed surface equals the enclosed charge over $$\varepsilon_0$$:

$$
\oint \vec{E}\cdot d\vec{A} = \frac{Q_{enc}}{\varepsilon_0}
$$

It gives fields quickly when symmetry is high. Example result, the parallel-plate capacitor:

$$
C = \frac{\varepsilon_r \varepsilon_0 A}{d}
$$

with plate area $$A$$ [m²], gap $$d$$ [m] and relative permittivity $$\varepsilon_r$$ of the dielectric (1 for vacuum,
about 80 for water at room temperature).

### Magnetic fields

Moving charges (currents) produce magnetic fields $$\vec{B}$$ [T]. **Ampère's law** (static form):

$$
\oint \vec{B}\cdot d\vec{\ell} = \mu_0 I_{enc}
$$

Two standard results:

$$
B_{wire} = \frac{\mu_0 I}{2\pi r}, \qquad B_{solenoid} = \mu_0 n I
$$

- $$I$$: current [A]; $$r$$: distance from a long straight wire [m]; $$n$$: turns per unit length of a long solenoid [1/m]

For scale, Earth's field at the surface is roughly 25–65 µT; a fridge magnet is a few mT; an MRI magnet is 1.5–3 T.

### Lorentz force

$$
\vec{F} = q\left(\vec{E} + \vec{v}\times\vec{B}\right), \qquad d\vec{F} = I\, d\vec{\ell}\times\vec{B}
$$

The magnetic part is always perpendicular to the velocity, so it does no work: it bends paths but never changes a
particle's speed. A charge moving perpendicular to a uniform $$B$$ circles with

$$
r = \frac{m v}{\lvert q \rvert B}, \qquad f_c = \frac{\lvert q \rvert B}{2\pi m}
$$

which is the principle behind mass spectrometers, cyclotrons and magnetrons.

### Induction

**Faraday's law** (with Lenz's sign): a changing magnetic flux through a loop induces an EMF opposing the change:

$$
\mathcal{E} = -\frac{d\Phi_B}{dt}, \qquad \Phi_B = \int \vec{B}\cdot d\vec{A}
$$

For a coil of $$N$$ turns, multiply by $$N$$. A coil of area $$A$$ rotating at $$\omega$$ in a uniform field produces
$$\mathcal{E}(t) = N B A \omega \sin\omega t$$: this is the AC generator. The same law defines self-inductance,
$$\mathcal{E} = -L\, dI/dt$$.

### Maxwell's equations (differential form, vacuum with sources)

$$
\nabla\cdot\vec{E} = \frac{\rho}{\varepsilon_0}, \qquad
\nabla\cdot\vec{B} = 0, \qquad
\nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}, \qquad
\nabla\times\vec{B} = \mu_0\vec{J} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}
$$

- $$\rho$$: charge density [C/m³]; $$\vec{J}$$: current density [A/m²]

The last term, the displacement current, lets a changing $$E$$ create $$B$$ just as a changing $$B$$ creates $$E$$. In
empty space the pair sustains itself as a wave travelling at $$c = 1/\sqrt{\mu_0\varepsilon_0}$$: light.

### Intuition and common mistakes

- **Field lines start on + and end on − charges; magnetic field lines never end.** That is all
  $$\nabla\cdot\vec{B} = 0$$ says: there are no magnetic monopoles.
- **Right-hand rules:** thumb along current, fingers curl along $$B$$. For $$\vec{v}\times\vec{B}$$, remember that the
  force on an electron is opposite to that on a proton.
- **Flux can change three ways:** changing $$B$$, changing area, or changing orientation. Motors, generators,
  transformers and induction heaters each use a different one.
- **Use SI consistently.** Gaussian units drop $$\varepsilon_0$$ and $$\mu_0$$ and many older references use them.

### Worked examples

**Example 1: Coulomb force.** Two +1 µC charges sit 10 cm apart. Find the force between them.

$$
F = (8.988\times10^{9})\frac{(10^{-6})^2}{(0.10)^2} = 0.899\ \text{N (repulsive)}
$$

Nearly a newton from a microcoulomb: everyday objects are electrically neutral to an astonishing degree.

**Example 2: Fields from currents.** Find $$B$$ 5 cm from a long wire carrying 10 A, and inside a long solenoid with
1000 turns/m carrying 2 A.

$$
B_{wire} = \frac{(4\pi\times10^{-7})(10)}{2\pi(0.05)} = 4.0\times10^{-5}\ \text{T} = 40\ \mu\text{T}
$$

$$
B_{sol} = (4\pi\times10^{-7})(1000)(2) = 2.51\times10^{-3}\ \text{T}
$$

The wire's field is comparable to Earth's, which is why a compass held near a single DC wire swings noticeably
(Ørsted's 1820 observation).

**Example 3: Electron in a magnetic field.** An electron moves at $$1.0\times10^{6}$$ m/s perpendicular to a 1.0 mT field.
Find its orbit radius and cyclotron frequency.

$$
r = \frac{(9.109\times10^{-31})(10^{6})}{(1.602\times10^{-19})(10^{-3})} = 5.69\ \text{mm}, \qquad
f_c = \frac{eB}{2\pi m_e} = 28.0\ \text{MHz}
$$

**Example 4: Generator EMF.** A 100-turn coil of area 0.01 m² spins at 60 rev/s in a 0.1 T field. Peak EMF:

$$
\mathcal{E}_{p} = N B A \omega = (100)(0.1)(0.01)(2\pi\cdot60) = 37.7\ \text{V} \quad (26.7\ \text{V RMS})
$$

### Related pages

- [DC and AC Circuits](/physics_circuits/)
- [Electromagnetic Spectrum](/physics_em_spectrum/)
- [AC Phases](/electricalphase/)

[← Physics contents](/physics_toc/)
