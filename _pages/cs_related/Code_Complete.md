---
layout: page
title: Code Complete
permalink: /codecomplete/
description: Chapter notes on Steve McConnell's Code Complete (2nd edition), a reference on the craft of software construction.
---

Reading notes on *Code Complete* (2nd edition) by Steve McConnell.


These are my own notes and summaries, not excerpts. If something here is useful, the book is worth buying.

### Why I'm reading it

The preface makes the point that a lot of working programmers never had formal software training. That's me: I
came to code through mechanical and nuclear engineering. What I want from the book:

- One reference for the day-to-day craft of writing code, not just theory.
- Checklists I can use on my own projects.
- Advice that isn't tied to one language or one trend.

McConnell's case for writing it is that construction, the actual building of the code, gets less attention in books
than requirements or project management, even though it's where most of the work happens.

# Notes

## Chapter 1: Welcome to Software Construction
Construction in software is the planning, designing, and checking of work. Mostly refers to the 
hands on part of creating something.

### 1.1: What is Software Construction?
Distinct set of activities:
- Problem definition
- Requirements development
- Construction planning
- Software architecture, or high level design
- Detailed design
- Coding and debugging
- Unit testing
- Integration Testing
- Integration
- System Testing
- Corrective Maintenance

Need to strike a balance between too much red tape and too little. This book focuses
on the coding and debugging side of the process.

### 1.2: Why is Software Construction Important?
My summary of the argument:
- It's where most of the time on a project goes.
- Everything else (requirements, design, testing) feeds into it or checks it.
- It's where one programmer can make the biggest difference to quality.
- The code is the one description of the software that is always up to date.
- Planning and docs sometimes get skipped. Writing the code never does.

### 1.3: How to Read This Book
Book meant to be read either cover to cover or by topic.

Specific programming tips on Chapter 6. 

If not sure where to start, go to 3.2 (determining kind of software).

## Chapter 2: Metaphors for a Richer Understanding of Software Dev.
Heuristics in design. Computer science has some of the most colorful language of any field.


### 2.1: The Importance of Metaphors
Developments arise out of analogies. By comparing the complex to the known, we 
can understand insights of the less-familiar topic. This use of metaphor
is called modeling.

Example from physics: kinetic theory treats gas molecules like tiny billiard balls bouncing off each other.
The model is too simple to be "true", but it explains pressure and temperature well enough to be very useful.

Wave theory of light was also developed from exploring similarities between light and sound.

In the 1973 Turing Award lecture, Charles Bachman described the change from the earth centered universe 
to the sun centered universe and compared it to the computer-centered data structure world to the database 
centered structured world.

### 2.2: How to Use Metaphors
Algorithm is a set of well-defined instructions for carrying out a task. An algorithm is predictable, (often) 
deterministic, and not subject to change (well not including probabilistic algorithms). 

Having directions that told you exactly how to solve each problem would make programming easier and more predictable.
However, the science is not that advanced yet. Conceptualizing the problem is often the most challenging part. Since
each problem is unique.

## Chapter 3: Measure Twice, Cut Once: Upstream Prerequisites
Software construction is and should be the longest step. Determining what tools you'll need before going into the 
process can save hours of headache and time.

### 3.1 Importance of Prerequisites
Good software comes from good habits at every stage, not just careful coding at the end. Fixing a requirements
mistake once the code is written costs far more than fixing it on paper.

The point of the prep work is to lower risk. Find the scary unknowns first, while they're cheap to deal with, so the
rest of the project is routine.

[← Code](/cs/)
