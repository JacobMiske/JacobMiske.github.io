---
layout: page
title: "Grasshopper: a Geant4 front end for radiation simulation"
permalink: /research/grasshopper/
description: Grasshopper makes Geant4 Monte Carlo radiation-transport simulations usable by engineers outside particle physics. IEEE NSS/MIC 2021 paper and MIT undergraduate thesis, 2020.
---

<p class="paper-meta">
A. Danagoulian, <strong>J. N. Miske</strong>, E. A. Klein · "Grasshopper, a Geant4 Front End: Validation and
Benchmarking" · IEEE Nuclear Science Symposium and Medical Imaging Conference (NSS/MIC) · October 2021 ·
<a href="https://doi.org/10.1109/NSS/MIC44867.2021.9875720">IEEE Xplore (DOI)</a><br>
<strong>J. N. Miske</strong> · "Developments and Benchmarking Applications for Grasshopper: a Geant4 Based Physics
Simulation Tool" · S.B. thesis, MIT Nuclear Science and Engineering · May 2020 · advisor A. Danagoulian ·
<a href="https://dspace.mit.edu/handle/1721.1/127307">DSpace@MIT</a>
</p>

<figure>
  <img src="/assets/projects/grasshopper-gui.png" alt="Particle tracks from a Grasshopper simulation in the Geant4 viewer" loading="lazy">
  <figcaption>Particle tracks from a Grasshopper simulation, shown in the Geant4 viewer. From the <a href="https://grasshopper.readthedocs.io/en/latest/">Grasshopper documentation</a>.</figcaption>
</figure>

## What Grasshopper is

[Geant4](https://geant4.web.cern.ch/) is CERN's toolkit for simulating how particles travel through matter. It's
powerful, but using it means writing and compiling C++. That's a high barrier for an engineer who just wants to
know how much shielding a source needs.

**Grasshopper** wraps Geant4 so a simulation can be described in a GDML geometry file instead of custom C++. It was
developed in Areg Danagoulian's group in MIT Nuclear Science and Engineering. The code is on
[GitHub](https://github.com/JacobMiske/grasshopper) and the documentation is on
[Read the Docs](https://grasshopper.readthedocs.io/en/latest/).

## Benchmarking

My undergraduate thesis checked whether Grasshopper's results match real measurements. The benchmarks covered alpha,
proton, beta, gamma and neutron radiation at energies from about 1 MeV to over 100 MeV. The documentation also
includes worked examples, such as alpha energy loss and beta transmission through water. In those tests, Grasshopper
matched the empirical results. The 2021 NSS/MIC paper presents Grasshopper's validation and benchmarking to the wider nuclear instrumentation community.

## My role

Sole author of the thesis, where I ran the benchmark studies, and co-author of the IEEE paper. The code repository
is hosted under my GitHub account.

## Related

At the same time I was a licensed operator at the MIT Nuclear Reactor Laboratory. I also surveyed background
radiation across the MIT campus, which is written up on my [Nuclear page](https://www.jacobmiske.com/p/nse.html).

[← All research](/research/)
