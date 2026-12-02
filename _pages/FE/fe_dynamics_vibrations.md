---
layout: page
title: FE Dynamics, Kinematics and Vibrations
permalink: /fe_dynamics_vibrations/
description: My FE Mechanical study notes on particle and rigid-body kinematics, Newton's second law, work-energy, impulse-momentum, impact and single-degree-of-freedom vibration.
mathjax: true
---

My notes on the **Dynamics, Kinematics, and Vibrations** knowledge area. Most FE dynamics
problems reduce to picking the right one of three tools: Newton's second law (when you need
an acceleration or force at an instant), work–energy (when you need a speed after a
displacement), or impulse–momentum (when you need a speed after a time interval or an impact).

* TOC
{:toc}

## Kinematics

### Particles

$$ v = \frac{ds}{dt}, \qquad a = \frac{dv}{dt} = v\frac{dv}{ds} $$

Constant acceleration only:

$$ v = v_0 + a t, \qquad s = s_0 + v_0 t + \tfrac{1}{2} a t^2, \qquad v^2 = v_0^2 + 2a(s - s_0) $$

**Projectile motion** (no drag): horizontal velocity is constant; vertical motion has
$$a = -g$$. For launch speed $$v_0$$ at angle $$\theta$$ over level ground:

$$ t_{flight} = \frac{2 v_0 \sin\theta}{g}, \qquad R = \frac{v_0^2 \sin 2\theta}{g}, \qquad h_{max} = \frac{v_0^2 \sin^2\theta}{2g} $$

These shortcut formulas only hold when launch and landing heights are equal.

**Normal and tangential components** (curved path of radius $$\rho$$):

$$ a_t = \frac{dv}{dt}, \qquad a_n = \frac{v^2}{\rho} $$

### Rigid bodies in plane motion

Rotation about a fixed axis, with angular position $$\theta$$, velocity $$\omega$$ and
acceleration $$\alpha$$ (all in radians):

$$ v = r\omega, \qquad a_t = r\alpha, \qquad a_n = r\omega^2 $$

Relative velocity between two points on the same rigid body:

$$ \vec{v}_B = \vec{v}_A + \vec{\omega} \times \vec{r}_{B/A} $$

A wheel rolling without slipping has $$v_{center} = r\omega$$ and its contact point is the
instantaneous center of zero velocity.

## Kinetics

### Newton's second law

$$ \sum \vec{F} = m\vec{a}_G, \qquad \sum M_G = I_G\,\alpha $$

For rotation about a fixed pivot O you can use $$\sum M_O = I_O \alpha$$ directly, with
$$I_O = I_G + m d^2$$.

Mass moments of inertia to remember: slender rod about its center $$\frac{1}{12} m L^2$$,
about an end $$\frac{1}{3} m L^2$$; solid disk or cylinder about its axis
$$\frac{1}{2} m r^2$$; thin ring $$m r^2$$; solid sphere $$\frac{2}{5} m r^2$$.

### Work and energy

$$ T_1 + U_{1\to2} = T_2 $$

- Kinetic energy: $$T = \tfrac{1}{2} m v_G^2 + \tfrac{1}{2} I_G \omega^2$$ (J)
- Gravity: $$U = -m g\,\Delta h$$; spring: $$U = -\tfrac{1}{2} k (x_2^2 - x_1^2)$$
- Friction does negative work $$-\mu_k N d$$ and is the usual non-conservative term

Power: $$P = \vec{F}\cdot\vec{v}$$, or $$P = T\omega$$ for a shaft.

### Impulse, momentum and impact

$$ m\vec{v}_1 + \int_{t_1}^{t_2} \sum \vec{F}\,dt = m\vec{v}_2 $$

In a collision with no external impulse, total linear momentum is conserved. The
**coefficient of restitution** relates separation to approach speed along the line of impact:

$$ e = \frac{v_{2}' - v_{1}'}{v_{1} - v_{2}} $$

$$e = 1$$ is perfectly elastic (kinetic energy conserved), $$e = 0$$ is perfectly plastic
(bodies stick together).

## Vibrations

### Free vibration, single degree of freedom

For a mass $$m$$ on a spring $$k$$:

$$ \omega_n = \sqrt{\frac{k}{m}}\ \ (\text{rad/s}), \qquad f_n = \frac{\omega_n}{2\pi}\ \ (\text{Hz}), \qquad \tau = \frac{1}{f_n} $$

For a mass hung from a spring, $$\omega_n = \sqrt{g/\delta_{st}}$$ where $$\delta_{st}$$ is the
static deflection.

Torsional system: $$\omega_n = \sqrt{k_t / I}$$, with $$k_t = G J / L$$ for a shaft.

### Damped vibration

Equation of motion $$m\ddot{x} + c\dot{x} + kx = 0$$:

$$ \zeta = \frac{c}{c_c} = \frac{c}{2\sqrt{k m}}, \qquad \omega_d = \omega_n \sqrt{1 - \zeta^2} $$

$$\zeta < 1$$ underdamped (oscillates), $$\zeta = 1$$ critically damped, $$\zeta > 1$$ overdamped.

### Forced vibration

For harmonic forcing $$F_0 \sin\omega t$$ the steady-state amplitude is

$$ X = \frac{F_0 / k}{\sqrt{\left(1 - r^2\right)^2 + \left(2\zeta r\right)^2}}, \qquad r = \frac{\omega}{\omega_n} $$

The amplitude peaks near $$r = 1$$ (resonance). Vibration isolation requires
$$r > \sqrt{2}$$.

## Common traps

- Using rpm in a formula that needs rad/s: multiply by $$2\pi/60$$.
- Using $$f_n$$ (Hz) where the problem asks for $$\omega_n$$ (rad/s), or vice versa.
- Forgetting the rotational kinetic energy of a rolling wheel.
- Applying projectile shortcut formulas when launch and landing heights differ.
- Using conservation of energy through an impact. Use momentum across the impact, then
  energy before or after it.
- Springs in series add like resistors in parallel: $$1/k_{eq} = \sum 1/k_i$$.

## Worked examples

### Example 1: Projectile

A ball is launched at 20 m/s and 30° above horizontal over level ground. Find the time of
flight, range and maximum height.

<details markdown="1">
<summary>Solution</summary>

$$ t = \frac{2(20)\sin 30^\circ}{9.81} = 2.04\ \text{s} $$

$$ R = \frac{(20)^2 \sin 60^\circ}{9.81} = 35.3\ \text{m}, \qquad h_{max} = \frac{(20)^2 \sin^2 30^\circ}{2(9.81)} = 5.10\ \text{m} $$

</details>

### Example 2: Block on an incline (work–energy)

A 5 kg block starts from rest and slides 4 m down a 30° incline with $$\mu_k = 0.2$$. Find its
speed at the bottom.

<details markdown="1">
<summary>Solution</summary>

Work by gravity: $$m g d \sin\theta = (5)(9.81)(4)(0.5) = 98.1$$ J.

Normal force $$N = m g\cos\theta = 42.5$$ N, so friction work is
$$-\mu_k N d = -(0.2)(42.5)(4) = -34.0$$ J.

$$ \tfrac{1}{2}(5) v^2 = 98.1 - 34.0 = 64.1\ \text{J} \;\Rightarrow\; v = 5.06\ \text{m/s} $$

Equivalently, $$v^2 = 2 g d(\sin\theta - \mu_k\cos\theta)$$; the mass cancels.

</details>

### Example 3: Damped spring–mass system

A 10 kg mass is supported by a spring with k = 4000 N/m and a damper with c = 80 N·s/m.
Find the undamped natural frequency, damping ratio and damped natural frequency.

<details markdown="1">
<summary>Solution</summary>

$$ \omega_n = \sqrt{\frac{4000}{10}} = 20\ \text{rad/s} \quad (f_n = 3.18\ \text{Hz},\ \tau = 0.314\ \text{s}) $$

$$ \zeta = \frac{80}{2\sqrt{(4000)(10)}} = \frac{80}{400} = 0.20 $$

$$ \omega_d = 20\sqrt{1 - 0.2^2} = 19.6\ \text{rad/s} $$

The system is underdamped and will oscillate as it decays.

</details>

### Example 4: Impact

A 2 kg puck moving at 3 m/s hits a stationary 1 kg puck head-on. The coefficient of
restitution is 0.5. Find both velocities after impact and the kinetic energy lost.

<details markdown="1">
<summary>Solution</summary>

Momentum: $$2(3) + 1(0) = 2 v_1' + 1 v_2' \Rightarrow 2v_1' + v_2' = 6$$

Restitution: $$v_2' - v_1' = e(v_1 - v_2) = 0.5(3) = 1.5$$

Solving: $$v_1' = 1.5$$ m/s and $$v_2' = 3.0$$ m/s (both in the original direction).

$$ T_1 = \tfrac{1}{2}(2)(3)^2 = 9.0\ \text{J}, \qquad T_2 = \tfrac{1}{2}(2)(1.5)^2 + \tfrac{1}{2}(1)(3)^2 = 6.75\ \text{J} $$

Energy lost: 2.25 J (25%).

</details>

---

[← FE Resources](/fe_toc/)
