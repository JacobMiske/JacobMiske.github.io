---
layout: page
title: "Modular Volumetric Actuators Using Motorized Auxetics"
permalink: /research/auxetic-actuators/
description: A servo-driven auxetic sphere that expands in every direction, linked into a pipe-crawling robot. Lipton, Chin, Miske, Rus, IEEE/RSJ IROS 2019.
---

<p class="paper-meta">
J. Lipton, L. Chin, <strong>J. Miske</strong>, D. Rus · IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) · November 2019<br>
Distributed Robotics Lab, MIT CSAIL ·
<a href="https://doi.org/10.1109/IROS40897.2019.8968187">IEEE Xplore (DOI)</a> ·
<a href="https://merge-lab.github.io/Auxbot_v1_IROS.pdf">PDF</a>
</p>

<figure>
  <img src="/assets/projects/auxetic-sphere.jpg" alt="The motorized auxetic sphere next to a pair of calipers" loading="lazy">
  <figcaption>The motorized auxetic sphere, with calipers for scale. Photo: Jacob Miske.</figcaption>
</figure>

## The problem

Robots that grow or shrink in volume usually do it with fluids (inflating a bladder) or heat. Both make actuators
slow, inefficient or prone to wear.

## The approach

We skipped fluids and heat entirely. A single servo motor opens and closes a shell made of linked plates, a kind of
**auxetic** structure that gets bigger in every direction at once when you pull on it. (Think of a Hoberman sphere,
the toy that expands from a ball to a globe.) We picked the shape for its symmetry, so it grows evenly instead of
bulging one way. Each unit carries its own motor, so you can chain them together like train cars.

## Results

- Fully opened, one unit's radius grows to about 119% of its closed size, and it can push with roughly 90 N, about
  the weight of a 9 kg mass.
- It's small when closed and switches between sizes fast.
- We chained three units into a robot that inches its way straight up the inside of a pipe, like an inchworm.

## My role

I joined Jeffrey Lipton in Daniela Rus's Distributed Robotics Lab as an undergraduate researcher (UROP) in 2018. I
helped fabricate auxetic spheres and cylinders, using waterjet cutting and FEA-tested designs. That was my
introduction to auxetics, which I've come back to throughout my PhD with Jeffrey Lipton, now at Northeastern.

[← All research](/research/)
