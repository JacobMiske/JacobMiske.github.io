---
layout: post
title: "Room Modes in a Motel Shower"
date: 2023-11-15 09:00:00 -0800
categories: physics acoustics
description: Working out the acoustic modes of a tiled shower stall from its size, and why one low note got so loud.
---

I was in Monterey for work, staying in a cheap motel. One night I was humming in the shower and hit a low note.
The sound got much louder all at once. I knew what had happened: I had found one of the shower's resonant
frequencies.

The shower was an odd shape. It was a tiled box about 6'6" tall, 4'6" long and 3' wide, with a thin glass door.
Hard walls on every side make a good echo chamber. So I went back later and did the math.

## The modes of a box

Sound in a closed box can only form standing waves at certain frequencies. For a box with sides $$L_x$$, $$L_y$$
and $$L_z$$, those frequencies are

$$f_{n_x n_y n_z} = \frac{c}{2}\sqrt{\left(\frac{n_x}{L_x}\right)^2 + \left(\frac{n_y}{L_y}\right)^2 + \left(\frac{n_z}{L_z}\right)^2}$$

Here $$c$$ is the speed of sound, and each $$n$$ is a whole number (0, 1, 2 and so on, not all zero).

A mode with just one non-zero $$n$$ is called an axial mode. The sound bounces between two facing walls, like the
floor and ceiling. These are usually the strongest. Modes that use two or three pairs of walls are weaker.

In my first note on this I called the shower a Helmholtz resonator. That was wrong. A Helmholtz resonator is a
volume of air with a neck, like a bottle you blow across. A shower has no neck. What I heard were room modes, the
same thing that makes the bass boom in a small room.

## The numbers

I used $$L_x = 1.98$$ m for the height, $$L_y = 1.37$$ m for the length, $$L_z = 0.91$$ m for the width, and
$$c = 343$$ m/s.

| Mode $$(n_x, n_y, n_z)$$ | Walls | Frequency |
|---|---|---|
| (1, 0, 0) | floor and ceiling | 86.6 Hz |
| (0, 1, 0) | ends | 125.1 Hz |
| (1, 1, 0) | floor, ceiling and ends | 152.2 Hz |
| (2, 0, 0) | floor and ceiling | 173.2 Hz |
| (0, 0, 1) | sides | 187.7 Hz |
| (1, 0, 1) | floor, ceiling and sides | 206.7 Hz |

The lowest mode runs floor to ceiling at about 87 Hz. The note I was humming was a low E, E2, which is 82.4 Hz.
That's 5% off, a bit less than a half step.

I'm fine with that. I guessed the size of the shower by eye. The real stall had a drain, a shower head and a door
that flexes. Each mode also covers a small band of pitches, not one exact number. And nobody hums a perfectly
steady note.

My first guess put the peak near 178 Hz, which is about twice E2, and I blamed my measurements for the gap. Once I
listed all the modes, the answer was plain. The strongest, lowest mode of the shower sits right next to that low E.
The second harmonic of my hum (164.8 Hz) also lands between two more modes, so a single note could set off more
than one.

## Why it gets louder

At a mode frequency, the sound bouncing off the walls comes back in step with your voice. Each bounce adds to the
last, and a standing wave builds up. Tile soaks up very little sound, so the wave lasts and the peak is sharp. A
bedroom with carpet has the same modes, but the soft stuff damps them too much to notice.

This same math is used to check studios and test rooms. If two walls give modes at the same pitch, that pitch
booms. That's why people who design studios avoid cubes. This shower's sides are about 2.2 : 1.5 : 1, which spreads
the low modes out fairly well. Good news for the next guest who sings in it.

## References

- Kinsler et al., *Fundamentals of Acoustics*, the chapter on cavities.
- [Note frequencies](https://muted.io/note-frequencies/) for the pitch of E2.

*Based on a shorter note on [my personal blog](https://www.jacobmiske.com/2023/11/resonant-shower-cavity-and-aquarium-in.html).*
