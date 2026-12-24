---
layout: page
title: "Reconfigurable Auxetic Devices (RADs) for Robotic Surface Manipulation"
permalink: /research/rads/
description: Reconfigurable auxetic lattices with built-in backlash that move objects across a robotic surface. Miske, Maya, Inkiad, Lipton, arXiv 2025.
---

<p class="paper-meta">
<strong>J. Miske</strong>, A. Maya, A. Inkiad, J. I. Lipton · arXiv:2512.00072 · November 2025<br>
Transformative Robotics Lab, Northeastern University ·
<a href="https://arxiv.org/abs/2512.00072">arXiv</a> ·
<a href="https://github.com/TransformativeRoboticsLab/Auxetic-Backlash-Model">code and data</a>
</p>

<figure>
  <img src="/assets/projects/rads-prototype.jpg" alt="The RADs prototype: an auxetic lattice driven by six servos" loading="lazy">
  <figcaption>The RADs prototype with six servos: the lattice without its frame (top left), mounted on the frame (top right), and the six regions of expansion and contraction across the surface (bottom). Figure 7 from Miske et al., <a href="https://arxiv.org/abs/2512.00072">arXiv:2512.00072</a>, <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>.</figcaption>
</figure>

## The idea

Most robotic surfaces push and pull on objects using ordinary materials, which get thinner when stretched (a positive
Poisson's ratio). Auxetic materials do the opposite: stretch them in one direction and they expand in the others.
That makes them a natural fit for surfaces that need to conform to a shape or grow and shrink locally.

The catch is that a normal auxetic lattice moves as one piece, since expanding one cell drags its neighbors along.
In this paper we add deliberate **backlash** (a small amount of slack) to the joints between unit cells, so one region
of the lattice can expand while its neighbors stay put until the slack is taken up.

## What we built

- Rotating-square auxetic unit cells, 35 mm across, 3D printed in PLA and assembled into 8×11 and 11×15 lattices.
- Two ways to control shape: reconfigurable mechanical locks, or a handful of servos mounted under the lattice that
  underactuate it (far fewer motors than cells).
- A simplified model that treats the coupling between cells as an activation function: nothing happens until the
  backlash is used up, then motion passes to the next cell.

## Results

- Modeled and measured surface area agree to within about 12%, checked with optical tracking and 3D scanning.
- Lattices were set to match airfoil profiles (NACA 0018 and NACA 2408).
- A servo-driven 11×15 lattice rolled a foam ball across the surface by contracting and expanding regions in sequence.
  We saw distinct stick-slip and back-rolling behaviors.

## My role

I'm first and corresponding author. I collected all of the data and produced the 2D modeling results. The work was
supported by Northeastern's Institute for Experimental Robotics.

## How it connects

This builds directly on the [RLABS lattice paper](/research/rlabs/) (2024) and on auxetic actuators I first worked
on as an undergraduate at MIT CSAIL ([IROS 2019](/research/auxetic-actuators/)).

[← All research](/research/)
