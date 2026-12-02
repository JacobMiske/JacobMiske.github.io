---
layout: page
title: AC Phases
permalink: /electricalphase/
description: How alternating current is generated, and why single-phase power pulses while balanced three-phase power is constant.
mathjax: true
---

### Alternating current

Electric current is the flow of charge through a conductor, usually copper or aluminum wire. By convention, current
points in the direction positive charge would move, which is opposite to the actual motion of the electrons in a metal.
In alternating current (AC) the direction reverses periodically, 60 times per second in North America and 50 in most of
the rest of the world.

### AC generation

A generator spins a magnetic field (the rotor) inside a stationary set of coils (the stator). As the rotor turns, the
magnetic flux through each coil rises and falls, and by Faraday's law (see [Electromagnetism](/physics_em/)) this
induces a sinusoidal voltage in the coil:

$$
v(t) = V_p \sin(\omega t), \qquad \omega = 2\pi f
$$

For a two-pole machine the electrical frequency $$f$$ [Hz] equals the rotation rate in revolutions per second, so a
60 Hz two-pole generator spins at 3600 rpm. A machine with $$p$$ poles produces $$f = p N / 120$$ for a speed of
$$N$$ rpm. Each **phase** is one coil (or set of series-connected coils) around the stator.

### Single-phase AC

Connect a resistive lamp of resistance $$R$$ across a single-phase supply. Its instantaneous power is

$$
p(t) = \frac{v(t)^2}{R} = \frac{V_p^2}{R}\sin^2(\omega t) = \frac{V_p^2}{2R}\left(1 - \cos 2\omega t\right)
$$

The power drops to zero twice per cycle, at each zero crossing of the voltage, so it pulses at $$2f$$ (120 Hz on a 60 Hz
grid). The average is $$V_p^2/(2R) = V_{rms}^2/R$$, which is why RMS values are used. An incandescent filament's thermal
mass smooths this out; an LED with a poor driver can visibly flicker.

### Three-phase AC

Place three coils 120° apart around the stator and you get three voltages offset by a third of a cycle:

$$
v_a = V_p \sin(\omega t), \quad v_b = V_p \sin(\omega t - 120^\circ), \quad v_c = V_p \sin(\omega t - 240^\circ)
$$

For a balanced resistive load the three $$\sin^2$$ terms sum to a constant, so the total power is constant:

$$
p_a + p_b + p_c = \frac{3 V_p^2}{2R}
$$

Constant power means constant torque on the generator shaft and smooth torque from three-phase motors. Three-phase
systems also deliver more power per unit of conductor material than single-phase ones, and their phase sequence creates
a rotating magnetic field that starts induction motors without extra hardware. In a wye connection the line-to-line
voltage is $$\sqrt{3}$$ times the line-to-neutral voltage (for example, 208 V and 120 V, or 480 V and 277 V). Worked
three-phase power calculations are on the [Circuits](/physics_circuits/) page.

[← Physics contents](/physics_toc/)
