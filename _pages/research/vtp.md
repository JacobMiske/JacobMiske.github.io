---
layout: page
title: "Viscous Thread Printing (VTP) for Production of Soft Robotic Fingers"
permalink: /research/vtp/
description: Printing variable-stiffness TPU foams on a standard desktop 3D printer to make soft robotic fingers and hands. Miske, Emery, Lipton, IEEE RoboSoft 2025.
---

<p class="paper-meta">
<strong>J. Miske</strong>, B. Emery, J. Lipton · IEEE 8th International Conference on Soft Robotics (RoboSoft) · April 2025<br>
Transformative Robotics Lab, Northeastern University ·
<a href="https://doi.org/10.1109/RoboSoft63089.2025.11020838">IEEE Xplore (DOI)</a>
</p>

<figure>
  <img src="/assets/projects/vtp-foam.jpg" alt="Microscope images of conventional polyurethane foam and VTP foam" loading="lazy">
  <figcaption>Conventional open-cell polyurethane foam (left) next to VTP foam (right), where a coiling thread of TPU builds up the structure. Figure 2 from Miske, Emery, Brown and Lipton, <a href="https://utw10945.utweb.utexas.edu/sites/default/files/2025/9%20Compression%2C%20Shear%2C%20and%20Flexural%20Durability%20of%20V.pdf">SFF 2025</a>, a follow-up study on the durability of VTP foams.</figcaption>
</figure>

## The problem

Soft robots use a lot of foam in their bodies and grippers, but usually off-the-shelf foam: one stiffness throughout,
or a few layers glued together. Getting a gripper with the right softness in the right places means cutting,
laminating and assembling by hand.

## The approach

**Viscous Thread Printing (VTP)** uses an ordinary material-extrusion (FDM) 3D printer in an unusual way. Instead of
laying down neat lines, it lets a viscous thread of thermoplastic polyurethane (TPU) coil and fold onto itself, a bit
like honey poured from a spoon, to build up a printed foam. Changing
the print settings changes how dense that foam is, so stiffness can vary from place to place within a single part.

## What we showed

- We printed whole fingers and hands in a single print, for a few dollars of TPU, with soft and stiff zones exactly
  where we wanted them.
- We bent fingers printed at different densities and measured how much force each took per degree of bend.
- A finite element model matched those measurements, so we can predict a finger's stiffness before printing it.
- The upshot: a cheap way for any lab with a desktop printer to make grippers tuned to the object they need to hold.

## My role

First author, working with Brett Emery and my advisor Jeffrey Lipton.

## Where it went next

Printed foams are a core part of my PhD work in the Transformative Robotics Lab. They led to "Northo," a printed
foam insole project funded by a Northeastern Spark Fund award, and I'm now CTO of **InLoop Foam, Inc.**, co-founded
with VTP co-author Brett Emery. This work was
[featured by Northeastern's College of Engineering](https://coe.northeastern.edu/news/creating-change-through-innovation/).

[← All research](/research/)
