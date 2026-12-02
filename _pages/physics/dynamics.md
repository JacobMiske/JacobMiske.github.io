---
layout: page
title: Dynamics
permalink: /physics_dynamics/
description: Kinematics, Newton's laws, work and energy, momentum, circular motion and rigid-body rotation with worked examples.
mathjax: true
---

Dynamics connects forces to motion. Kinematics describes motion (position, velocity, acceleration); kinetics explains it
with forces and torques.

### Kinematics

For a particle with position $$\vec{r}(t)$$ [m]:

$$
\vec{v} = \frac{d\vec{r}}{dt}, \qquad \vec{a} = \frac{d\vec{v}}{dt} = \frac{d^2\vec{r}}{dt^2}
$$

For **constant** acceleration $$a$$ [m/s²] along one axis, with initial position $$x_0$$ and velocity $$v_0$$:

$$
v = v_0 + a t, \qquad x = x_0 + v_0 t + \tfrac{1}{2} a t^2, \qquad v^2 = v_0^2 + 2a(x - x_0)
$$

Projectile motion (no drag) treats horizontal and vertical directions independently: constant $$v_x$$, and
$$a_y = -g$$ with $$g = 9.81\ \text{m/s}^2$$.

### Newton's laws and momentum

$$
\sum \vec{F} = m\vec{a} = \frac{d\vec{p}}{dt}, \qquad \vec{p} = m\vec{v}
$$

- $$m$$: mass [kg]; $$\vec{p}$$: linear momentum [kg·m/s]

The impulse of a force equals the change in momentum it causes, $$\vec{J} = \int \vec{F}\,dt = \Delta \vec{p}$$
[N·s]. With no external force, total momentum is conserved, which is the starting point for every collision problem.

### Work, energy and power

$$
W = \int \vec{F} \cdot d\vec{r}, \qquad KE = \tfrac{1}{2} m v^2, \qquad PE_{grav} = m g h, \qquad PE_{spring} = \tfrac{1}{2} k x^2
$$

$$
W_{net} = \Delta KE, \qquad P = \frac{dW}{dt} = \vec{F}\cdot\vec{v}
$$

- $$W$$, $$KE$$, $$PE$$: energy [J]; $$P$$: power [W]; $$k$$: spring stiffness [N/m]; $$h$$: height [m]

When only conservative forces do work, $$KE + PE$$ is constant.

### Circular motion

A particle moving on a circle of radius $$r$$ [m] at speed $$v$$ has a centripetal (center-directed) acceleration

$$
a_c = \frac{v^2}{r} = \omega^2 r
$$

which requires a net inward force $$F_c = m v^2 / r$$. In a frame rotating with the particle this appears as an outward
**centrifugal** pseudo-force of the same magnitude, $$F_{centrifugal} = m v^2/r$$. It is not a real interaction; it is
the bookkeeping term that makes Newton's law work in an accelerating frame.

### Rigid-body rotation

Angular quantities mirror the linear ones:

| Linear | Rotational | Units |
|---|---|---|
| position x | angle θ | rad |
| velocity v | angular velocity ω | rad/s |
| acceleration a | angular acceleration α | rad/s² |
| mass m | moment of inertia I | kg·m² |
| force F | torque τ | N·m |
| momentum p = mv | angular momentum L = Iω | kg·m²/s |

For rotation about a fixed axis:

$$
\tau = I\alpha, \qquad KE_{rot} = \tfrac{1}{2} I \omega^2, \qquad I = \int r^2\, dm, \qquad v = \omega r
$$

Common moments of inertia about the central axis: solid cylinder or disk $$\tfrac{1}{2} m R^2$$; thin hoop $$m R^2$$;
solid sphere $$\tfrac{2}{5} m R^2$$; slender rod about its center $$\tfrac{1}{12} m L^2$$.

The **parallel axis theorem** shifts an axis by distance $$d$$ from the center of mass:

$$
I = I_{cm} + m d^2
$$

A body that rolls without slipping has $$v_{cm} = \omega R$$ and total kinetic energy
$$\tfrac{1}{2} m v_{cm}^2 + \tfrac{1}{2} I_{cm}\omega^2$$.

### Intuition and common mistakes

- **Centripetal is a direction, not a new force.** Gravity, tension, friction or a normal force supplies it. Do not add
  an extra "centripetal force" to an inertial-frame free body diagram.
- **Use rad/s.** Convert rpm with $$\omega = 2\pi N / 60$$.
- **Energy for speeds, Newton for forces.** If the question asks for a speed after some distance, conservation of
  energy is usually faster than integrating $$F = ma$$.
- **Rolling objects are slower than sliding ones** on the same slope, because part of the potential energy goes into
  spin. The more mass far from the axis, the slower it goes, regardless of total mass or radius.
- Moment of inertia depends on the axis; always state which one.

### Worked examples

**Example 1: Projectile.** A ball is launched at 20 m/s, 35° above horizontal, over flat ground. Find time of flight,
range and peak height (no drag).

$$
t = \frac{2 v_0 \sin\theta}{g} = \frac{2(20)(0.574)}{9.81} = 2.34\ \text{s}
$$

$$
R = \frac{v_0^2 \sin 2\theta}{g} = \frac{(400)(0.940)}{9.81} = 38.3\ \text{m}, \qquad
h_{max} = \frac{(v_0 \sin\theta)^2}{2g} = 6.71\ \text{m}
$$

**Example 2: Rolling down a ramp.** A solid cylinder rolls without slipping from rest down a ramp, dropping 2 m in
height. Find its speed at the bottom.

Energy conservation with $$I = \tfrac{1}{2} m R^2$$ and $$\omega = v/R$$:

$$
m g h = \tfrac{1}{2} m v^2 + \tfrac{1}{2}\left(\tfrac{1}{2} m R^2\right)\frac{v^2}{R^2} = \tfrac{3}{4} m v^2
\;\Rightarrow\; v = \sqrt{\tfrac{4}{3} g h} = 5.11\ \text{m/s}
$$

A frictionless sliding block would reach $$\sqrt{2gh} = 6.26$$ m/s and a thin hoop only $$\sqrt{gh} = 4.43$$ m/s.

**Example 3: Flywheel.** A 100 kg solid steel disk of radius 0.5 m spins at 3000 rpm. Find its stored energy and the
constant torque needed to reach that speed from rest in 60 s.

$$
I = \tfrac{1}{2}(100)(0.5)^2 = 12.5\ \text{kg·m}^2, \qquad \omega = \frac{2\pi (3000)}{60} = 314.2\ \text{rad/s}
$$

$$
KE = \tfrac{1}{2}(12.5)(314.2)^2 = 6.17\times10^{5}\ \text{J} \approx 0.171\ \text{kWh}
$$

$$
\alpha = \frac{314.2}{60} = 5.24\ \text{rad/s}^2, \qquad \tau = I\alpha = 65.4\ \text{N·m}
$$

**Example 4: Flat curve.** What friction coefficient does a car need to round an unbanked 50 m radius curve at
20 m/s (72 km/h)?

Friction supplies the centripetal force: $$\mu m g \ge m v^2/r$$, so

$$
\mu \ge \frac{v^2}{r g} = \frac{400}{(50)(9.81)} = 0.82
$$

That is about the limit for dry asphalt, and far above what a wet or icy road offers.

### Related pages

- [Statics](/physics_statics/)
- [Energy Physics notes](/energyphysics/)
- [Physics Glossary](/physicsglossary/)

[← Physics contents](/physics_toc/)
