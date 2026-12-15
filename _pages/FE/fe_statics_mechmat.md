---
layout: page
title: FE Statics and Mechanics of Materials
permalink: /fe_statics_mechmat/
description: My FE Mechanical study notes on equilibrium, trusses, friction, centroids, stress, strain, beams, torsion, pressure vessels, combined loading and buckling.
mathjax: true
---

My notes on the two solid-mechanics areas of the FE Mechanical exam: **Statics** and
**Mechanics of Materials**. Together they make up a large share of the exam, and the
same skills (free-body diagrams, sign conventions, unit bookkeeping) feed straight into
the Mechanical Design and Analysis questions. The relevant equations are all in the free
[NCEES FE Reference Handbook](https://ncees.org/exams/fe-exam/); the point of these notes is
knowing which one to reach for and how to avoid the usual mistakes.

* TOC
{:toc}

## Statics

### Equilibrium

A rigid body is in static equilibrium when the net force and the net moment about any
point are both zero:

$$ \sum \vec{F} = 0, \qquad \sum \vec{M}_O = 0 $$

In 2-D this gives three independent scalar equations ($$\sum F_x = 0$$, $$\sum F_y = 0$$,
$$\sum M = 0$$), so you can solve for at most three unknown reactions on one body. In 3-D
there are six.

The moment of a force about point O is

$$ \vec{M}_O = \vec{r} \times \vec{F}, \qquad \lvert M_O \rvert = F\,d $$

where $$\vec{r}$$ runs from O to any point on the line of action and $$d$$ is the
perpendicular distance from O to the line of action (N·m or ft-lbf).

Support types and their unknowns (2-D):

| Support | Unknown reactions |
|---|---|
| Roller / smooth surface | 1 force, normal to surface |
| Pin / hinge | 2 force components |
| Fixed (built-in) | 2 force components + 1 moment |
| Cable / two-force member | 1 force along the member |

### Trusses

Members are assumed pinned at their ends and loaded only at joints, so every member is a
**two-force member** carrying pure tension or compression.

- **Method of joints:** equilibrium of each pin ($$\sum F_x = \sum F_y = 0$$). Start at a
  joint with no more than two unknowns.
- **Method of sections:** cut through no more than three members and take moments about
  the point where two of the cut members intersect. This is usually the fastest way to get a
  single member force on the exam.
- **Zero-force members:** at an unloaded joint with two non-collinear members, both are zero
  force; at an unloaded joint with three members where two are collinear, the third is zero
  force.

### Friction

Dry (Coulomb) friction: the friction force adjusts to whatever equilibrium requires, up to a
limit.

$$ F \le \mu_s N \;\;\text{(no slip)}, \qquad F = \mu_k N \;\;\text{(sliding)} $$

On an incline, a block is on the verge of slipping when $$\tan\theta = \mu_s$$.

Belt friction (flat belt or rope wrapped on a drum):

$$ \frac{T_1}{T_2} = e^{\mu \beta} $$

with $$T_1$$ the tight-side tension, $$T_2$$ the slack-side tension and $$\beta$$ the
wrap angle in **radians**.

### Centroids and moments of inertia

Centroid of a composite area:

$$ \bar{x} = \frac{\sum A_i \bar{x}_i}{\sum A_i}, \qquad \bar{y} = \frac{\sum A_i \bar{y}_i}{\sum A_i} $$

Holes are entered as negative areas.

Parallel-axis theorem (area moment of inertia about an axis a distance $$d$$ from a
parallel centroidal axis):

$$ I = I_c + A d^2 $$

Shapes worth knowing cold (centroidal axes): rectangle $$I = \frac{b h^3}{12}$$; solid
circle $$I = \frac{\pi d^4}{64}$$, polar $$J = \frac{\pi d^4}{32}$$.

## Mechanics of Materials

### Stress, strain and Hooke's law

| Quantity | Definition | Units |
|---|---|---|
| Normal stress | axial force / area | Pa, psi |
| Normal strain | change in length / original length | dimensionless |
| Shear strain | change in angle (rad) | dimensionless |
| Young's modulus E | slope of the linear stress–strain curve | Pa, psi |
| Shear modulus G | shear stress / shear strain | Pa, psi |

$$ \sigma = \frac{P}{A}, \qquad \varepsilon = \frac{\delta}{L}, \qquad \sigma = E\varepsilon, \qquad \tau = G\gamma $$

Axial deformation of a uniform bar and the isotropic relation between the elastic constants:

$$ \delta = \frac{P L}{A E}, \qquad G = \frac{E}{2(1+\nu)} $$

where $$\nu$$ is Poisson's ratio ($$\varepsilon_{lat} = -\nu\,\varepsilon_{axial}$$).

Thermal strain and the stress that develops if the bar is fully restrained:

$$ \varepsilon_{th} = \alpha\,\Delta T, \qquad \sigma_{th} = -E\alpha\,\Delta T $$

(compressive for heating). See also my [thermal stress and pressure vessel notes](/fe_thermal_stress_vessels/).

### Torsion of circular shafts

$$ \tau = \frac{T r}{J}, \qquad \phi = \frac{T L}{G J} $$

- $$T$$ = torque (N·m), $$r$$ = radius to the point of interest (max at the outer surface)
- $$J$$ = polar moment of inertia: solid $$\frac{\pi d^4}{32}$$, hollow $$\frac{\pi (d_o^4 - d_i^4)}{32}$$
- $$\phi$$ = angle of twist in **radians**

For a solid shaft the maximum shear stress simplifies to $$\tau_{max} = \frac{16 T}{\pi d^3}$$.
Power transmitted: $$P = T\omega$$ with $$\omega$$ in rad/s.

### Beams

Sign convention and relationships between load $$w$$, shear $$V$$ and moment $$M$$:

$$ \frac{dV}{dx} = -w, \qquad \frac{dM}{dx} = V $$

So the change in moment between two points equals the area under the shear diagram, and
the maximum moment occurs where the shear crosses zero.

Flexure formula and transverse shear:

$$ \sigma = -\frac{M y}{I} \;\;\Rightarrow\;\; \sigma_{max} = \frac{M c}{I} = \frac{M}{S}, \qquad \tau = \frac{V Q}{I b} $$

- $$y$$ = distance from the neutral axis, $$c$$ = distance to the extreme fiber, $$S = I/c$$ section modulus
- $$Q$$ = first moment of the area beyond the point of interest about the neutral axis, $$b$$ = width at that point
- For a rectangle, $$\tau_{max} = \frac{3V}{2A}$$ at the neutral axis

Deflection formulas for standard cases (cantilever, simply supported, point and uniform
loads) are tabulated in the handbook. Superposition is allowed in the linear-elastic range.

### Thin-walled pressure vessels

Valid when the wall thickness is small compared with the radius (roughly $$t < r/10$$):

$$ \text{Cylinder:}\quad \sigma_{hoop} = \frac{p r}{t}, \qquad \sigma_{axial} = \frac{p r}{2t} $$

$$ \text{Sphere:}\quad \sigma = \frac{p r}{2t} $$

The hoop stress is twice the axial stress, which is why cylinders split lengthwise.

### Stress transformation and Mohr's circle

For plane stress $$(\sigma_x, \sigma_y, \tau_{xy})$$:

$$ \sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} $$

$$ \tau_{max,\,in\text{-}plane} = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}, \qquad \tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y} $$

The center of Mohr's circle is the average normal stress and the radius is the maximum
in-plane shear stress. Rotating the element by $$\theta$$ corresponds to rotating $$2\theta$$
on the circle.

### Column buckling

Euler critical load for a long, slender, pinned-pinned column, generalized with an effective
length factor $$K$$:

$$ P_{cr} = \frac{\pi^2 E I}{(K L)^2} $$

Ideal values of $$K$$: pinned–pinned 1, fixed–free 2, fixed–pinned about 0.7, fixed–fixed 0.5.
Use the **smallest** $$I$$ of the cross-section; the column buckles about its weak axis.

## Common traps

- Forgetting that a distributed load acts at its centroid (the middle for uniform, one third
  from the large end for triangular) when replacing it with a resultant.
- Using diameter where the formula wants radius (torsion, hoop stress) or vice versa.
- Angle of twist and belt wrap angle are in radians, not degrees.
- Mixing MPa and mm with N and m. N/mm² = MPa is a handy consistent set.
- Mohr's circle: the angle on the circle is $$2\theta$$; the element angle is half of it.
- Buckling: picking the strong-axis moment of inertia, or the wrong $$K$$ for the end conditions.
- Thin-wall formulas use the mean (or inner) radius, not the diameter.

## Worked examples

### Example 1: Simply supported beam

A 6 m simply supported beam carries a 12 kN point load 2 m from the left support. The
beam is a 100 mm wide by 200 mm deep rectangle. Find the support reactions, maximum
bending moment and maximum bending stress.

<details markdown="1">
<summary>Solution</summary>

Moments about the left support A:

$$ R_B (6) = 12(2) \;\Rightarrow\; R_B = 4\ \text{kN}, \qquad R_A = 12 - 4 = 8\ \text{kN} $$

Shear is +8 kN up to the load and −4 kN after it, so the maximum moment is under the load:

$$ M_{max} = R_A (2\ \text{m}) = 16\ \text{kN·m} $$

Section properties:

$$ I = \frac{b h^3}{12} = \frac{(0.1)(0.2)^3}{12} = 6.667\times10^{-5}\ \text{m}^4, \qquad c = 0.1\ \text{m} $$

$$ \sigma_{max} = \frac{M c}{I} = \frac{(16{,}000)(0.1)}{6.667\times10^{-5}} = 24\ \text{MPa} $$

Tension on the bottom fiber, compression on top.

</details>

### Example 2: Shaft in torsion

A solid steel shaft (G = 80 GPa) of diameter 40 mm and length 1.5 m transmits a torque of
500 N·m. Find the maximum shear stress and the angle of twist.

<details markdown="1">
<summary>Solution</summary>

$$ \tau_{max} = \frac{16 T}{\pi d^3} = \frac{16(500)}{\pi (0.04)^3} = 39.8\ \text{MPa} $$

$$ J = \frac{\pi d^4}{32} = \frac{\pi (0.04)^4}{32} = 2.513\times10^{-7}\ \text{m}^4 $$

$$ \phi = \frac{T L}{G J} = \frac{(500)(1.5)}{(80\times10^9)(2.513\times10^{-7})} = 0.0373\ \text{rad} = 2.14^\circ $$

</details>

### Example 3: Pressure vessel

A cylindrical tank of radius 0.5 m and wall thickness 10 mm holds gas at 2 MPa gauge.
Find the hoop and axial stresses.

<details markdown="1">
<summary>Solution</summary>

Check thin-wall: $$t/r = 0.01/0.5 = 0.02 < 0.1$$, so thin-wall theory applies.

$$ \sigma_{hoop} = \frac{p r}{t} = \frac{(2)(500)}{10} = 100\ \text{MPa}, \qquad \sigma_{axial} = \frac{p r}{2t} = 50\ \text{MPa} $$

</details>

### Example 4: Principal stresses

At a point, $$\sigma_x = 80$$ MPa, $$\sigma_y = -20$$ MPa and $$\tau_{xy} = 30$$ MPa. Find the
principal stresses, the maximum in-plane shear stress and the principal angle.

<details markdown="1">
<summary>Solution</summary>

Center and radius of Mohr's circle:

$$ C = \frac{80 + (-20)}{2} = 30\ \text{MPa}, \qquad R = \sqrt{50^2 + 30^2} = 58.3\ \text{MPa} $$

$$ \sigma_1 = 30 + 58.3 = 88.3\ \text{MPa}, \qquad \sigma_2 = 30 - 58.3 = -28.3\ \text{MPa} $$

$$ \tau_{max} = R = 58.3\ \text{MPa} $$

$$ \theta_p = \tfrac{1}{2}\tan^{-1}\!\left(\frac{2(30)}{80-(-20)}\right) = \tfrac{1}{2}\tan^{-1}(0.6) = 15.5^\circ $$

</details>

---

[← FE Resources](/fe_toc/)
