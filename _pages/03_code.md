---
layout: page
title: Code
permalink: /cs/
description: Practical programming notes for engineers and researchers who code, covering Python, C++, Monte Carlo simulation, embedded boards, Git, the web and the cloud.
---

I write code as an engineer. I use it to run experiments, crunch data, simulate physics and build tools other
people in the lab can use. Most of it is Python. I use C++ when speed or a framework needs it, small boards for
hardware, and Ruby and Jekyll for this site.

These pages are the guides I wish I'd had. They're written for engineers and researchers, not full-time software
developers.

## Goals for these notes

- **Get someone from zero to useful.** Each guide should take a working engineer from "never used it" to "can
  build something real" in an afternoon.
- **Show, don't just tell.** Every page has examples you can run, plus a list of common mistakes.
- **Stay practical.** Cover the 20% of each tool that does 80% of the work, and link out for the rest.
- **Track my own learning.** The cloud notes and book notes are a record of what I'm studying now.

### What I'm working toward

- Microsoft Azure: Fundamentals certification, then beyond.
- Amazon Web Services: Solutions Architect Associate, then beyond.
- Front-end work in React that I can show.
- Solid beginner-level C++ (and some C#).
- A working grasp of product ownership.
- Breadth across the software side of engineering.

## Where to start

| If you want to... | Start with |
|---|---|
| Analyze data or fit a model | [Python for engineers](/python_engineering/) |
| Make a lab tool other people can click on | [PyQt5 GUIs](/pyqt_gui/) |
| Hook up sensors, motors or LEDs | [Embedded and IoT basics](/embedded_basics/) |
| Simulate radiation or particle transport | [Monte Carlo and Geant4](/montecarlo_geant4/) |
| Stop losing work, and share code | [Version control with Git](/gitstrategies/) |
| Decode a word you keep hearing | [Code glossary](/codeglossary/) |

## 1. Scientific computing

Goal: write analysis and simulation code that is correct, fast enough and easy to rerun.

| Page | What it covers |
|---|---|
| 1.1 [Python for engineers](/python_engineering/) | NumPy, pandas, SciPy curve fits and ODEs, FFTs, Matplotlib, units, reproducible environments |
| 1.2 [C++ essentials for scientific code](/cpp_essentials/) | References and pointers, `std::vector`, RAII, CMake, debugging |
| 1.3 [Monte Carlo particle transport and Geant4](/montecarlo_geant4/) | The method from scratch in Python, then the core Geant4 ideas. Related research: [Grasshopper](/research/grasshopper/) |

## 2. Tools for the lab

Goal: turn a script into something a labmate can use, and connect code to hardware.

| Page | What it covers |
|---|---|
| 2.1 [PyQt5 GUIs for lab tools](/pyqt_gui/) | Windows, signals and slots, live plots, worker threads |
| 2.2 [Embedded and IoT basics](/embedded_basics/) | ESP8266 and Raspberry Pi GPIO, servos, I2C and SPI sensors, MQTT and HTTP |
| 2.3 [RPi car](/rpicar/) | Short project log from a Raspberry Pi car |

## 3. Workflow

Goal: habits that keep code safe, shareable and readable.

| Page | What it covers |
|---|---|
| 3.1 [Version control with Git](/gitstrategies/) | Commits, branches, merge vs. rebase, undoing mistakes, a cheat sheet |
| 3.2 [Code glossary](/codeglossary/) | Plain-language definitions of common terms |
| 3.3 [Code Complete notes](/codecomplete/) | Chapter notes on Steve McConnell's book on writing software |

## 4. Web

Goal: know enough of the web stack to build and host small sites like this one.

| Page | What it covers |
|---|---|
| 4.1 [Jekyll and GitHub Pages](/jekyll_notes/) | How this site is built |
| 4.2 [My websites](/mywebsites/) | The sites I run and where they're hosted |
| 4.3 [JS reading](/jsreading/) | Notes on JavaScript scope and closures |

## 5. Cloud certifications

Goal: pass the AWS and Azure exams above, and keep notes worth rereading.

| Page | What it covers |
|---|---|
| 5.1 [AWS notes](/aws_notes) | Overview of AWS services and the Solutions Architect exam |
| 5.2 [Design resilient architectures](/aws_dra) | Exam domain 1 |
| 5.3 [Design performant architectures](/aws_dpa) | Exam domain 2 |
| 5.4 [Design secure architectures](/aws_dsa) | Exam domain 3 |
| 5.5 [Design cost-optimized architectures](/aws_da) | Exam domain 4 (just a start so far) |
| 5.6 [AWS practice questions](/aws_arch_associate_questions) | Solutions Architect Associate practice questions |
| 5.7 [Azure notes](/azure_notes) | Azure Fundamentals and beyond |

## Next up

- Finish the AWS notes for exam domain 4, cost-optimized architectures.
- A React page to go with the front-end goal.
- Expand the RPi car log into a full write-up.

The [Posts](/blog/) page also has longer technical write-ups, like
[ranking poker hands with one sort key](/code/python/2021/04/04/ranking-poker-hands.html).
