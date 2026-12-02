---
layout: page
title: Statics
permalink: /physics_statics/
description: Equilibrium of rigid bodies, free body diagrams, friction, and support reactions with worked examples.
mathjax: true
---

Statics is the study of bodies that are not accelerating. It is the foundation of structural and machine design: before
asking how something moves or deforms, you need the forces acting on it.

### Equilibrium conditions

A rigid body is in static equilibrium when the net force and the net moment about **any** point are both zero:

$$
\sum \vec{F} = 0, \qquad \sum \vec{M}_O = 0
$$

- $$\vec{F}$$: force vectors acting on the body [N]
- $$\vec{M}_O = \vec{r} \times \vec{F}$$: moment of a force about point $$O$$ [N·m], where $$\vec{r}$$ [m] runs from $$O$$ to any point on the force's line of action

In 2D this gives three independent scalar equations:

$$
\sum F_x = 0, \qquad \sum F_y = 0, \qquad \sum M_z = 0
$$

so a planar rigid body can be solved for at most three unknown reactions. If there are more unknowns than independent
equations the problem is **statically indeterminate** and you need deformation (stiffness) information to solve it.

### Moments

The scalar moment of a force in the plane is

$$
M = F \, d
$$

where $$d$$ [m] is the perpendicular distance from the pivot to the force's line of action. A **couple** is a pair of
equal and opposite forces separated by a distance; it produces a pure moment with no net force, and its moment is the
same about every point.

### Supports and their reactions

| Support | Reactions it can supply (2D) | Unknowns |
|---|---|---|
| Roller / frictionless surface | Force normal to the surface | 1 |
| Cable or link | Tension along the cable | 1 |
| Pin (hinge) | Force in any direction (two components) | 2 |
| Fixed (built-in, cantilever root) | Two force components and a moment | 3 |

### Distributed loads

A distributed load $$w(x)$$ [N/m] can be replaced, for equilibrium purposes only, by a single resultant equal to its
area, acting through its centroid:

$$
F_R = \int w(x)\, dx, \qquad \bar{x} = \frac{\int x\, w(x)\, dx}{\int w(x)\, dx}
$$

A uniform load $$w_0$$ over length $$L$$ becomes $$w_0 L$$ acting at $$L/2$$. A triangular load rising from 0 to $$w_0$$
becomes $$w_0 L/2$$ acting at $$2L/3$$ from the zero end.

### Dry friction (Coulomb model)

$$
F_f \le \mu_s N \quad \text{(no slip)}, \qquad F_f = \mu_k N \quad \text{(sliding)}
$$

- $$N$$: normal force [N]
- $$\mu_s, \mu_k$$: static and kinetic friction coefficients [dimensionless], usually $$\mu_k < \mu_s$$

A block on a slope of angle $$\theta$$ stays put as long as $$\tan\theta \le \mu_s$$, independent of its mass.

### Internal forces in beams

Cutting a beam at position $$x$$ exposes an internal shear force $$V$$ [N] and bending moment $$M$$ [N·m]. They are
related to the applied distributed load by

$$
\frac{dV}{dx} = -w(x), \qquad \frac{dM}{dx} = V
$$

so the bending moment is extremal where the shear force crosses zero. (Sign conventions vary between textbooks; pick one
and keep it.)

### Intuition and common mistakes

- **Draw the free body diagram first.** Isolate the body, replace every support and contact with the reaction it can
  provide, and only then write equations. Most statics errors are FBD errors.
- **Choose the moment point wisely.** Summing moments about a point where two unknown forces act eliminates both from
  that equation.
- **Friction is an inequality.** $$\mu_s N$$ is the *maximum* available static friction, not the friction force. Solve
  for the friction needed for equilibrium, then check it against $$\mu_s N$$.
- **Resultants of distributed loads are only for external equilibrium.** To find internal shear and moment at a cut,
  use only the part of the load on one side of the cut.
- Mass is in kg; weight is $$mg$$ in N with $$g = 9.81\ \text{m/s}^2$$.

### Worked examples

**Example 1: Simply supported beam.** A 4 m beam rests on a pin at A ($$x = 0$$) and a roller at B ($$x = 4$$ m). A
10 kN point load acts at $$x = 1$$ m. Find the reactions and the maximum bending moment (ignore beam weight).

Moments about A:

$$
R_B (4) - (10)(1) = 0 \;\Rightarrow\; R_B = 2.5\ \text{kN}
$$

Vertical forces: $$R_A = 10 - 2.5 = 7.5$$ kN. The horizontal reaction at A is zero since there are no horizontal loads.
The shear changes sign under the load, so the maximum moment is there:

$$
M_{max} = R_A (1\ \text{m}) = 7.5\ \text{kN·m}
$$

**Example 2: Cantilever.** A 2 m cantilever carries a uniform load of 200 N/m along its length and a 500 N point load at
its free tip. Find the reactions at the wall.

The distributed load is equivalent to 400 N at 1 m from the wall. Vertical equilibrium gives a wall shear reaction of

$$
V = 500 + 400 = 900\ \text{N}
$$

Moment equilibrium about the wall gives the fixed-end moment:

$$
M = (500)(2) + (400)(1) = 1400\ \text{N·m}
$$

**Example 3: Hanging load and friction check.** A 100 kg mass hangs from two symmetric cables, each making 30° with the
horizontal. Find the cable tension. Separately, will a block rest on a 30° ramp with $$\mu_s = 0.4$$?

Vertical equilibrium of the knot: $$2T\sin 30^\circ = mg$$, so

$$
T = \frac{(100)(9.81)}{2(0.5)} = 981\ \text{N}
$$

Each cable carries the full weight even though there are two of them, because shallow cables waste most of their tension
pulling sideways. For the ramp: $$\tan 30^\circ = 0.577 > 0.4$$, so the block slides. The steepest ramp it can rest on
is $$\arctan(0.4) = 21.8^\circ$$.

### Related pages

- [Dynamics](/physics_dynamics/): what happens when the sums are not zero
- [Physics Glossary](/physicsglossary/)

[← Physics contents](/physics_toc/)
