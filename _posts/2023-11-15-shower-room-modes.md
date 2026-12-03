---
layout: post
title: "Room Modes in a Motel Shower"
date: 2023-11-15 09:00:00 -0800
categories: physics acoustics
description: Estimating the acoustic modes of a tiled shower stall from its dimensions, and why one low note got so much louder.
---

On a work trip to Monterey, I was humming in a motel shower when one low note suddenly got much louder.
The stall was a tiled box about 6'6" tall, 4'6" long and 3' wide, closed by a glass door. Hard walls on
every side make it a good acoustic cavity, and the jump in loudness was the voice lining up with one of its
standing waves. This post works out which one.

## Modes of a rectangular box

For a rigid-walled rectangular cavity with sides $$L_x$$, $$L_y$$, $$L_z$$, the pressure standing waves have
frequencies

$$f_{n_x n_y n_z} = \frac{c}{2}\sqrt{\left(\frac{n_x}{L_x}\right)^2 + \left(\frac{n_y}{L_y}\right)^2 + \left(\frac{n_z}{L_z}\right)^2}$$

where $$c$$ is the speed of sound and the $$n$$ are non-negative integers, not all zero. Room acousticians sort
these into three families:

- **Axial modes** have one non-zero index and bounce between a single pair of opposite walls. They are usually the strongest.
- **Tangential modes** have two non-zero indices and involve four walls.
- **Oblique modes** have all three indices non-zero and involve every surface. They are the weakest.

A closed box like this is sometimes called a Helmholtz resonator, but that's not quite right. A Helmholtz
resonator is a volume of air coupled to the outside through a neck, and its single low resonance comes from the
air in the neck bouncing on the springy volume behind it. A shower stall has no neck. Its resonances are the room
modes above, the same physics that gives small rooms their boomy bass notes.

## The numbers

With $$L_x = 1.98$$ m (height), $$L_y = 1.37$$ m (length), $$L_z = 0.91$$ m (width) and $$c \approx 343$$ m/s:

| Mode $$(n_x, n_y, n_z)$$ | Type | Frequency |
|---|---|---|
| (1, 0, 0) | axial, floor to ceiling | 86.6 Hz |
| (0, 1, 0) | axial, end to end | 125.1 Hz |
| (1, 1, 0) | tangential | 152.2 Hz |
| (2, 0, 0) | axial, floor to ceiling | 173.2 Hz |
| (0, 0, 1) | axial, side to side | 187.7 Hz |
| (1, 0, 1) | tangential | 206.7 Hz |

The lowest mode is the floor-to-ceiling axial mode at about 87 Hz. The note that set it off was the low E of a
baritone voice, E2 at 82.4 Hz. That's about 5% off, a little under one semitone. A few things close the gap:

- The dimensions were estimated by eye, and a real stall isn't a perfect box: there's a drain, a shower head,
  and a glass door that flexes and leaks.
- Air temperature matters a bit. Warm, humid air raises $$c$$ by a few percent, which would push the mode higher,
  so this one works against the match.
- Every mode has a finite bandwidth. The glass door and gaps let energy escape, which lowers the quality factor
  and broadens each peak. A hummed note also wobbles in pitch and carries harmonics.

The harmonics are worth checking. The second harmonic of E2 is 164.8 Hz, which sits between the (1,1,0) mode at
152 Hz and the second floor-to-ceiling mode at 173 Hz. A voice drives both the fundamental and its overtones, so
one sung note can excite more than one mode. In my first quick estimate I had written that the resonance was
near 178 Hz and blamed my measurements for the mismatch with 82 Hz. Listing every mode shows the answer was
simpler: the strongest, lowest mode of the stall sits right next to that low E.

## Why it gets louder

At a mode frequency, the wall reflections arrive back in phase with the source and build a standing wave. The
sound pressure at the walls and corners (and at your ears, if you're standing near a pressure antinode) can rise
well above what the same voice would produce in open air. Hard tile absorbs very little, so the energy decays
slowly and the peak is sharp. In a carpeted bedroom the same modes exist but are damped too heavily to notice.

This is the same calculation used to check small rooms such as studios, listening rooms and test enclosures. When
the axial modes from two dimensions land on the same frequency, they stack up and that frequency booms. That's why
studio designers avoid cubes and simple ratios like 1:2. This stall's ratios are about 2.2 : 1.5 : 1, which spreads
the low modes out reasonably well.

## References

- Standing waves in rectangular cavities: any acoustics text, for example Kinsler et al., *Fundamentals of Acoustics*, chapter on cavities and waveguides.
- [Note frequencies](https://muted.io/note-frequencies/) for the pitch of E2.

*Adapted from a shorter note on [my personal blog](https://www.jacobmiske.com/2023/11/resonant-shower-cavity-and-aquarium-in.html).*
