---
layout: page
title: Builds
permalink: /builds/
description: Things Jacob Miske has built on his own time, from a scanned laser projector and high-voltage power supplies to an e-bike conversion and a Raspberry Pi fish feeder.
---

These are things I've built outside of work and research, mostly as a student at MIT. They're where I learned a lot
of the hands-on skills I use now: electronics, embedded code, CAD and a lot of trial and error. For published
research, see [Research & Projects](/research/).

* TOC
{:toc}

## Scanned laser projector (ScALP)

<div class="build" markdown="1">
<figure>
  <img src="/assets/projects/laser-projector.jpg" alt="Galvo laser projector build on a workbench" loading="lazy">
</figure>
<div markdown="1">

*2019 · with Ben Sheffer and Laurel Wright · [short video](https://youtu.be/1TnCAUlPkPM)*

A scanned laser projector draws an image with a single laser dot. A pair of fast mirrors (galvos) sweeps the beam
across a wall so quickly that your eye sees a full picture, the same way a sparkler leaves a trail. Laser light shows
use them because they're bright and can cover a whole wall, but complete kits are rare: you have to make your own
vector graphics and build your own electronics to drive the mirrors.

With two friends, I proposed an open-source, briefcase-sized projector to MIT's ProjX student project program. The
plan was a 600 mW RGB laser module and a 30,000-points-per-second galvo set, driven by a Raspberry Pi through a custom
interface board, with a code library to turn ordinary images, video and text into vector graphics the projector can
draw. The parts budget came to about $320. On the hardware side, I worked with white analog lasers and a 30 kpps
galvo set from eBay, aiming for a portable projector that takes in a video and draws it with a single scanned
point.

</div>
</div>

## High-voltage power supplies

*For a high-voltage electrode testing setup*

I built a set of high-voltage power supplies that could deliver up to 1 mA at any voltage from −10 kV to +10 kV,
and wrote the control software for them in Python with the PyQt5 GUI library. A lot of the structure came from
patterns I'd used before in C++ projects.

## E-bike conversion ("the Shogun")

<div class="build" markdown="1">
<figure>
  <img src="/assets/projects/ebike.jpg" alt="Blue bicycle converted with a front hub motor" loading="lazy">
</figure>
<div markdown="1">

*2017*

I wanted a fast, low-stress way to get around Boston, so I converted a Shogun Trail Breaker bike with an
e-bike kit. The kit's hub motor went in the front wheel, and a friend gave me a set of A123 LiFePO₄ cells for the
battery. The bike pulls more than 1 kW when it speeds up. I used a watt meter to measure how much energy it took to
ride from MIT to Harvard without pedaling.

Not everything worked the first time. The first hub motor had a fault in its Hall-effect sensors, which tell the
controller where the rotor is, so I had to order a replacement. The kit also arrived without an inner tube.

</div>
</div>

## Chain-drive electric scooter

Most electric scooters today use hub motors. They're simple and easy to control, but you can't gear them, so you
can't trade top speed for torque. I was handed down an old scooter frame and rebuilt it around a chain drive, with a
new motor controller and a battery management system.

## Hydrogen torch

<div class="build" markdown="1">
<figure>
  <img src="/assets/projects/hydrogen-torch.jpg" alt="Brass fittings of the hydrogen torch" loading="lazy">
</figure>
<div markdown="1">

*Summer 2018 · with a friend*

A stack of stainless steel plates splits water into hydrogen and oxygen by electrolysis, and the gas feeds a small
torch. Builds like this are common online. In ours, we kept the cells at a constant basic pH, which makes the water
conduct better and produces more gas for the same battery power. A makeshift welder's torch handle made the flame
easy to hold, and a flashback arrester kept the flame from burning back into the gas cell.

</div>
</div>

## East Campus handcar train

<figure>
  <img src="/assets/projects/handcar-train.png" alt="SolidWorks model of a train of linked carts" loading="lazy">
</figure>

A design for a train of carts, pulled by a lawnmower engine, to carry up to 20 people around (slowly) at MIT's East
Campus. I used SolidWorks to work out how to join the different frame pieces, and ran simple finite element analysis
(FEA) to find where the structure would be most stressed.

## Fuzz pedal

<div class="build" markdown="1">
<figure>
  <img src="/assets/projects/fuzz-pedal.jpg" alt="Hand-labeled fuzz guitar pedal enclosure" loading="lazy">
</figure>
<div markdown="1">

A guitar fuzz pedal that grew out of my work with audio equipment. It takes a mono ¼" input and outputs a distorted
signal. Potentiometers change the resistance in the circuit, which changes how much the signal is boosted and how
much it wavers and breaks up, so you can shape the tone.

</div>
</div>

## LED curtain

<div class="build" markdown="1">
<figure>
  <img src="/assets/projects/led-curtain.jpg" alt="LED curtain glowing on a dorm hall wall" loading="lazy">
</figure>
<div markdown="1">

A frame of Color Kinetics LED boards built to be seen from outside, started by people on my MIT living hall, which I worked on with them. The code is on [GitHub](https://github.com/itf/led-curtain-2).

</div>
</div>

## Fish feeder

<div class="build" markdown="1">
<figure>
  <img src="/assets/projects/fish-feeder.jpg" alt="Raspberry Pi fish feeder mounted on an aquarium" loading="lazy">
</figure>
<div markdown="1">

*2019*

I got a fish, named Blue, in January 2019. To keep him fed while I went home for the summer, I built a hopper wheel
over the tank. A spare Raspberry Pi counts the seconds since its last feeding, and once a day it tells a servo to turn
the wheel a little, which drops a small amount of food into the tank.

</div>
</div>

## IoT reminder buttons

A set of buttons by my desk, wired to an ESP8266 board, that send web requests through IFTTT and ThingSpeak to email
me. When I want to remember something, I write a note next to a button and tap it. A day later I get an email telling
me to look at the note. It was a simple way to learn how IoT requests work.

## Restoring a pump organ

<div class="build" markdown="1">
<figure>
  <img src="/assets/projects/reed-organ.jpg" alt="Antique pump reed organ" loading="lazy">
</figure>
<div markdown="1">

Some housemates were given an old pump reed organ by a local owner who could no longer care for it. Veneer and trim
were falling off and everything was coated in dust. After we cleaned it, my friends and I worked out how to repair
its unusual parts.

</div>
</div>
