---
layout: page
title: Code Complete
permalink: /codecomplete/
description: Chapter notes on Steve McConnell's Code Complete (2nd edition), a reference on the craft of software construction.
---

Reading notes on *Code Complete* (2nd edition) by Steve McConnell.


If you haven't had much formal training, you are in good company: about 50,000 new developers
enter the professional world each year (BLS 2004), but only 35,000 degrees are awarded
each year.

### Key Benefits
- Complete software-construction reference
- Ready-to-use checklists
- State of the art info
- Larger perspective
- Absence of hype
- Concepts applicable to most common languages
- Code examples

### Why was this written?

- Topic of construction neglected
- Construction is important
- No comparable book is written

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
- Construction is a large part of software development
- Construction is the central activity in software development
- With a focus on construction, the individual can improve enormously
- Construction's product, source code, is only accurate description of the software.
- Construction is guaranteed to be done.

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

Kinetic theory of gases was based on a "billiard ball" model. Gas molecules were thought to have 
mass and to collide elastically, as billiard balls do, and many useful theorems were developed from 
this model.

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
Common denominator of programmers who build high-quality software is their use of high-quality practices. Emphasize 
quality at the beginning, middle, and end of the project.

The goal is risk reduction: a good project planner clears major risks out of the way as early as possible so that the 
bulk of the project can proceed as smoothly as possible.

[← Code](/cs/)
