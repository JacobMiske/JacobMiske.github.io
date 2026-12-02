---
layout: page
title: Code Glossary
permalink: /codeglossary/
description: Plain-language definitions of programming and computing terms that come up when engineers start writing serious code.
mathjax: true
---

Vocabulary I wanted to pin down at some point, written for engineers who code rather than for computer scientists.
Links point to the longer pages on this site where a term matters most.

[A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) ·
[L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [Y](#y)

## A

### API (Application Programming Interface)
The set of functions, classes or web requests a piece of software exposes for other code to use. `numpy.linspace`
is part of NumPy's API; a web service's API is usually a set of URLs that accept and return JSON.

### Algorithmic complexity (Big-O)
How the running time or memory of an algorithm grows with input size $$n$$. $$O(n)$$ means doubling the input roughly
doubles the time; $$O(n^2)$$ means it quadruples. It describes scaling, not absolute speed.

## B

### Breakpoint
A marker that tells a debugger to pause the program at a given line so you can inspect variables. See
[debugging in C++](/cpp_essentials/#debugging).

### Branch
In version control, an independent line of development. In Git, a branch is a lightweight label pointing to a commit.
See the [Git guide](/gitstrategies/#branches).

### Buffer
A block of memory holding data temporarily while it moves between places, for example samples from an ADC waiting to
be written to disk.

## C

### Closure
A function bundled together with the variables from the scope where it was defined, so it can still use them after
that scope has finished. See [JS reading](/jsreading/).

### Compiler
A program that translates source code (C++, for example) into machine code before it runs. Contrast with
*interpreter*.

### Continuous integration (CI)
Automatically building and testing the code on a server every time someone pushes a change, so breakage is caught
immediately. GitHub Actions is a common CI service.

## D

### Dependency
A library or tool your code needs in order to run. Record dependencies with exact versions (`requirements.txt`,
`CMakeLists.txt`) so others can reproduce your environment.

### Debugger
A tool (pdb for Python; gdb or lldb for C++) that runs a program step by step, pauses at breakpoints and shows
variable values.

## E

### Environment variable
A named value set in the shell and inherited by programs started from it, such as `PATH` (where to look for
executables) or `PYTHONPATH`. Often used for configuration and for keeping secrets out of source code.

### Event loop
A loop at the core of GUI and network programs that waits for events (a click, a timer, incoming data) and dispatches
each to its handler. See [PyQt5 GUIs](/pyqt_gui/).

## F

### Floating point
The way computers store real numbers: a fixed number of significant bits plus an exponent. Most decimal fractions
can't be represented exactly (`0.1 + 0.2 != 0.3`), so compare floats with a tolerance.

### Framework
A library that provides the overall structure of a program and calls *your* code at the right moments, rather than
you calling it. Qt, Flask and Geant4 are frameworks.

## G

### Garbage collection
Automatic freeing of memory that the program can no longer reach. Python and JavaScript do this; C++ instead frees
resources deterministically when objects go out of scope (see RAII).

### GPIO (General-Purpose Input/Output)
Pins on a microcontroller or single-board computer that software can set high or low, or read. See
[embedded basics](/embedded_basics/).

## H

### Hash
A fixed-size fingerprint computed from data. Git identifies every commit by a hash of its contents; dictionaries use
hashes to look up keys quickly.

### Heap and stack
Two regions of memory. The *stack* holds local variables and is freed automatically when a function returns; it is
fast but small. The *heap* holds objects with longer or dynamic lifetimes (anything made with `new`, or the contents
of a `std::vector`).

## I

### IDE (Integrated Development Environment)
An editor bundled with build, debug and navigation tools, such as VS Code, PyCharm or CLion.

### Immutable
Unable to change after creation. Python strings and tuples are immutable; lists are not. Immutable data is easier to
reason about and safe to share between threads.

### Interpreter
A program that reads and executes source code directly, line by line or via bytecode, without a separate compile
step. Python is normally interpreted.

## J

### JSON (JavaScript Object Notation)
A text format for structured data built from objects (`{"key": value}`), arrays, strings, numbers, booleans and
`null`. The common language of web APIs and a good format for small data and configuration.

## K

### Kernel
The core of an operating system, managing memory, processes and hardware. The word also names the process that runs
code in a Jupyter notebook.

## L

### Library
A collection of reusable code you call from your own program (NumPy, the C++ standard library).

### Linker
The build step after compilation that combines object files and libraries into one executable, resolving references
between them. "Undefined reference" errors come from the linker.

## M

### Memory leak
Memory a program allocates and never frees, so usage grows until the program slows or crashes. Common in C++ code
that uses raw `new` without a matching `delete`.

### MQTT
A lightweight publish/subscribe messaging protocol for sensors and IoT devices, built around a central broker. See
[embedded basics](/embedded_basics/#getting-data-off-the-board-mqtt).

## N

### Namespace
A named scope that keeps identifiers from colliding. `std::vector` lives in the `std` namespace; in Python, each module
is a namespace.

## O

### Object-oriented programming
Organizing code around *objects* that bundle data with the functions (*methods*) that operate on it. A `Material`
class with a `transmission()` method is an example.

## P

### Pointer
A variable holding the memory address of another value. Powerful but error-prone; modern C++ prefers references and
smart pointers. See [C++ essentials](/cpp_essentials/#values-references-and-pointers).

### Pull request
A request to merge one branch into another, presented on GitHub as a reviewable diff with comments.

## R

### Race condition
A bug where the result depends on the unpredictable timing of two threads or processes accessing shared data.

### RAII (Resource Acquisition Is Initialization)
The C++ idiom of tying a resource (memory, a file, a lock) to an object's lifetime so it is released automatically.
See [C++ essentials](/cpp_essentials/#raii-resources-clean-themselves-up).

### Recursion
A function that solves a problem by calling itself on a smaller version of the problem, with a base case that stops
the chain.

### Refactoring
Restructuring code to make it clearer or easier to change without changing what it does. Tests make refactoring safe.

### Regular expression (regex)
A compact pattern language for searching and extracting text, e.g. `r"\d+\.\d+"` matches a decimal number.

### REST
A style of web API where resources have URLs and are manipulated with HTTP methods (`GET` to read, `POST` to create,
and so on), usually exchanging JSON.

## S

### Shell
The command-line program (bash, zsh) that reads commands you type, runs programs and shows their output. Shells
differ slightly in syntax and built-in commands, but all let you chain programs together and automate tasks with
scripts.

### Static site generator
A tool that turns templates and Markdown into plain HTML files ahead of time, so the web server only serves files.
This site is built with one, Jekyll. See [Jekyll notes](/jekyll_notes/).

## T

### Thread
An independent sequence of execution inside one program. Threads share memory, which makes communication easy and
race conditions possible.

### Type
The kind of value a variable holds (integer, float, string, array) and so which operations make sense on it.
C++ checks types at compile time; Python checks them while running.

## U

### Unit test
A small automated test of one function or class in isolation, such as checking that a fit recovers known parameters
from synthetic data. `pytest` is the usual Python tool.

## V

### Vectorization
Writing computations as operations on whole arrays instead of explicit loops, so they run in optimized compiled code.
See [Python for engineers](/python_engineering/#numpy-think-in-arrays).

### Version control
A system that records the history of changes to files, so you can compare versions, revert, and collaborate. Git is
the dominant one. See the [Git guide](/gitstrategies/).

### Virtual environment
An isolated folder with its own Python interpreter and packages, so each project can have its own dependency
versions. See [reproducible environments](/python_engineering/#reproducible-environments).

## Y

### YAML
A human-readable configuration format based on indentation and `key: value` pairs. Jekyll's `_config.yml` and page
front matter are YAML.

[← Code](/cs/)
