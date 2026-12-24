---
layout: page
title: "Reconfigurable Lattice of Auxetic Backlash Structures for Shape-Changing Surfaces"
permalink: /research/rlabs/
description: A printed lattice of auxetic cells with backlash that can be locked into different shapes. Miske, Stevens, Lipton, 2024.
---

<p class="paper-meta">
<strong>J. N. Miske</strong>, A. G. Stevens, J. I. Lipton · Solid Freeform Fabrication Symposium (SFF) · 2024<br>
Northeastern University and Oak Ridge National Laboratory ·
<a href="https://utw10945.utweb.utexas.edu/sites/default/files/2024/30%20Reconfigurable%20Lattice%20of%20Auxetic%20Backlash%20Stru.pdf">full paper (PDF)</a>
</p>

<figure>
  <img src="/assets/projects/rlabs-lattice.jpg" alt="RLABS unit cells and the shapes a printed lattice can take" loading="lazy">
  <figcaption>RLABS unit cells (A), how the auxetic cells dilate across the lattice (B, C), and a printed lattice moving from a flat state into curved 3D states (D). Figure 1 from Miske, Stevens and Lipton, <a href="https://utw10945.utweb.utexas.edu/sites/default/files/2024/30%20Reconfigurable%20Lattice%20of%20Auxetic%20Backlash%20Stru.pdf">SFF 2024</a>.</figcaption>
</figure>

## The idea

Many shape-changing structures are built from one unit cell repeated across a grid. That repetition makes them stable,
but it also locks every cell into moving the same way. **RLABS** (Reconfigurable Lattice of Auxetic Backlash
Structures) gives each joint a little slack, so the lattice has many more possible configurations. It can then be
set, or locked, into the shape a task needs.

## What we did

- We 3D printed the lattices on ordinary desktop (FFF) printers.
- The hard part was the math. When some joints are loose and others are locked, the number of ways the lattice can
  move keeps changing. We came up with a method to map out every shape it can reach and how it moves between them.
- We built several shape-changing parts from the same lattice to show how flexible the idea is.

## Context

This work overlaps with my 2024 GRO internship at Oak Ridge National Laboratory, where I worked on 3D printing
large-scale auxetic structures. The 2025 [RADs paper](/research/rads/) takes the
same backlash idea further, adding servo actuation.

[← All research](/research/)
