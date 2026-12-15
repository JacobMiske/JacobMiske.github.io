---
layout: page
title: Physics
permalink: /physics_toc/
description: A structured set of physics reference notes, from statics through reactor kinetics, written from an engineering point of view.
mathjax: true
---

These are my physics reference notes. They're set up the way an engineer tends to need them, and they lean toward
mechanics, energy and nuclear engineering.

## Goals for these notes

- **One place to look things up.** Each page gives the main equations, with every variable and SI unit spelled out.
- **Build intuition, not just recall.** Each page says what the equations mean, and where people usually slip.
- **Use real numbers.** Each page has a few worked examples you can check by hand.
- **Back up the FE notes.** The mechanics, circuits and thermo pages give the theory behind the
  [FE exam notes](/fe_toc/), which focus on solving problems fast.
- **Support my research.** The nuclear and spectrum pages cover what I use in radiation detection and reactor work.

## How each page is laid out

1. The core ideas and equations, with units.
2. Intuition and common mistakes.
3. Worked examples.
4. Links to related pages and outside sources.

## Reading paths

| If you're... | Read in this order |
|---|---|
| Studying for the FE | 1.1 → 1.2 → 2.2 → 3.1, then the matching [FE pages](/fe_toc/) |
| New to nuclear engineering | 5.1 → 4.1 → 4.2 |
| Working on energy systems | 3.1 → 3.2 → 2.3 |

## 1. Mechanics

Goal: solve force, motion and energy problems from a free body diagram.

| Page | What it covers |
|---|---|
| 1.1 [Statics](/physics_statics/) | Equilibrium, free body diagrams, supports, friction, beam reactions |
| 1.2 [Dynamics](/physics_dynamics/) | Kinematics, Newton's laws, energy and momentum, circular motion, rigid-body rotation |

## 2. Electricity and magnetism

Goal: go from Maxwell's equations to the circuits and power systems engineers actually build.

| Page | What it covers |
|---|---|
| 2.1 [Electromagnetism basics](/physics_em/) | Coulomb, Gauss, Ampère and Faraday laws, the Lorentz force, Maxwell's equations |
| 2.2 [DC and AC circuits](/physics_circuits/) | Kirchhoff's laws, RC transients, phasors and impedance, AC and three-phase power |
| 2.3 [AC phases](/electricalphase/) | How generators make single- and three-phase power |

## 3. Energy and thermodynamics

Goal: track energy through a system, and know the limits on turning heat into work.

| Page | What it covers |
|---|---|
| 3.1 [Thermodynamics fundamentals](/physics_thermo/) | The four laws, ideal gases, entropy, the Carnot limit, heat transfer |
| 3.2 [Physics of Energy notes](/energyphysics/) | Reading notes on mechanical, electrical, thermal, solar and wind energy |

## 4. Nuclear

Goal: understand where nuclear energy comes from and how a reactor is kept under control.

| Page | What it covers |
|---|---|
| 4.1 [Fission, fusion and reactivity](/physics_nuclear/) | Binding energy, fission and fusion, the multiplication factor, reactivity units, delayed neutrons, reactor kinetics, xenon poisoning |
| 4.2 [8.21 Lecture 19: nuclear overview](/821L19/) | Lecture notes on fission, fusion and uranium supply |

## 5. Light and spectroscopy

Goal: link photon energy to what a detector or spectrometer measures.

| Page | What it covers |
|---|---|
| 5.1 [Electromagnetic spectrum](/physics_em_spectrum/) | Photon energy, spectral bands, blackbody radiation, UV-Vis, ionizing radiation, Cherenkov light |
| 5.2 [Beer-Lambert law](/beerlambert/) | Absorbance and concentration in UV-Vis spectroscopy |

## Reference

- [Physics glossary](/physicsglossary/): short definitions of terms used across these pages.

## Next up

- **Fluids:** pressure, buoyancy, Bernoulli, and when it breaks down.
- **Waves and acoustics:** standing waves and resonance. The [shower room modes](/physics/acoustics/2023/11/15/shower-room-modes.html)
  post is a start.
- **Radiation interactions with matter:** to sit between the nuclear and spectrum pages.
