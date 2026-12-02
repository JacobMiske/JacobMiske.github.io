---
layout: page
title: C++ Essentials for Scientific Code
permalink: /cpp_essentials/
description: The parts of modern C++ an engineer actually needs to read and write simulation code, from RAII and references to std::vector, CMake and debugging.
---

You don't need all of C++ to work productively on scientific code. Simulation frameworks like Geant4 (see
[Monte Carlo and Geant4](/montecarlo_geant4/)), finite-element solvers and instrument drivers mostly use a
well-defined subset. This page covers that subset using C++17. Every example compiles with
`c++ -std=c++17 -Wall -Wextra file.cpp`.

**Contents:** [Compiling](#compiling-and-running) · [Values, references, pointers](#values-references-and-pointers) ·
[std::vector](#stdvector-is-your-default-container) · [RAII](#raii-resources-clean-themselves-up) ·
[Classes](#a-small-class) · [Headers](#splitting-code-into-headers-and-sources) · [CMake](#cmake-basics) ·
[Debugging](#debugging) · [Pitfalls](#common-pitfalls)

## Compiling and running

```cpp
// hello.cpp
#include <iostream>

int main() {
    std::cout << "Hello from C++17\n";
    return 0;
}
```

```bash
c++ -std=c++17 -Wall -Wextra -O2 hello.cpp -o hello
./hello
```

Turn warnings on from day one (`-Wall -Wextra`); they catch real bugs such as unused results, sign-comparison
mistakes and uninitialized variables. Use `-O2` for production runs and `-O0 -g` while debugging.

## Values, references and pointers

C++ copies by default. Passing a large object by value copies all of it, which is the most common accidental slowdown
for people coming from Python.

```cpp
#include <iostream>
#include <vector>

// By value: the function gets its own copy (expensive for big data)
double sum_copy(std::vector<double> v) {
    double s = 0; for (double x : v) s += x; return s;
}

// By const reference: no copy, and the compiler stops you modifying it
double sum_ref(const std::vector<double>& v) {
    double s = 0; for (double x : v) s += x; return s;
}

// By non-const reference: used when the function should modify the caller's object
void scale(std::vector<double>& v, double k) {
    for (double& x : v) x *= k;    // note the & : modify in place
}

// Pointer: can be null, can be re-pointed. Use when "no object" is a valid answer.
const double* find_first_negative(const std::vector<double>& v) {
    for (const double& x : v) if (x < 0) return &x;
    return nullptr;
}

int main() {
    std::vector<double> data{1.0, 2.0, -3.0, 4.0};
    scale(data, 2.0);
    std::cout << sum_copy(data) << " " << sum_ref(data) << "\n";   // 8 8
    if (const double* p = find_first_negative(data)) {
        std::cout << "first negative: " << *p << "\n";              // -6
    }
}
```

Rule of thumb: pass small types (`int`, `double`) by value, everything else by `const&`, use `&` when the function
must modify its argument, and use a pointer only when null is meaningful.

## std::vector is your default container

`std::vector` is a contiguous, resizable array that manages its own memory. Use it instead of `new[]`/`delete[]`.

```cpp
#include <cmath>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    const std::size_t n = 1000;
    const double pi = std::acos(-1.0);
    std::vector<double> t(n), y(n);          // n zero-initialized elements each

    for (std::size_t i = 0; i < n; ++i) {
        t[i] = 0.001 * i;
        y[i] = std::sin(2.0 * pi * 5.0 * t[i]);
    }

    std::vector<double> peaks;
    peaks.reserve(16);                       // avoid repeated reallocation if you know roughly how many
    for (std::size_t i = 1; i + 1 < n; ++i)
        if (y[i] > y[i - 1] && y[i] > y[i + 1]) peaks.push_back(t[i]);

    double mean = std::accumulate(y.begin(), y.end(), 0.0) / y.size();
    std::cout << "peaks found: " << peaks.size() << ", mean: " << mean << "\n";
    std::cout << "bounds-checked access: " << y.at(10) << "\n";   // .at() throws if out of range
}
```

A 2D grid is best stored as one flat vector with index arithmetic, which keeps memory contiguous:

```cpp
#include <iostream>
#include <vector>

struct Grid {
    std::size_t nx, ny;
    std::vector<double> data;
    Grid(std::size_t nx_, std::size_t ny_) : nx(nx_), ny(ny_), data(nx_ * ny_, 0.0) {}
    double& operator()(std::size_t i, std::size_t j) { return data[j * nx + i]; }
};

int main() {
    Grid T(100, 50);              // e.g. a temperature field
    T(10, 20) = 300.0;
    std::cout << T(10, 20) << " K\n";
}
```

## RAII: resources clean themselves up

**R**esource **A**cquisition **I**s **I**nitialization means an object acquires a resource in its constructor and
releases it in its destructor. Because destructors run automatically when an object goes out of scope (including when
an exception is thrown) you never leak files, memory or locks. `std::vector`, `std::ofstream`,
`std::unique_ptr` and `std::lock_guard` all work this way.

```cpp
#include <fstream>
#include <iostream>
#include <memory>
#include <string>

class Detector {
public:
    explicit Detector(std::string name) : name_(std::move(name)) {
        std::cout << "open " << name_ << "\n";
    }
    ~Detector() { std::cout << "close " << name_ << "\n"; }
    void record(double e) { std::cout << name_ << " recorded " << e << " MeV\n"; }
private:
    std::string name_;
};

int main() {
    {
        std::ofstream out("results.csv");     // file opened here
        out << "energy_MeV\n1.25\n";
    }                                         // ...and closed here, automatically

    auto det = std::make_unique<Detector>("HPGe");   // heap object with a single owner
    det->record(1.33);
    // no delete needed: ~Detector runs when det goes out of scope
}
```

If you find yourself writing `new` and `delete` by hand, reach for `std::make_unique` (single owner) or, rarely,
`std::make_shared` (genuinely shared ownership) instead. Note that some frameworks, Geant4 included, take ownership of
objects you create with `new` and delete them for you, so read the framework's rules before wrapping its objects.

## A small class

```cpp
#include <cmath>
#include <iostream>
#include <stdexcept>

class Material {
public:
    Material(double density_kg_m3, double mu_mass_m2_kg)
        : rho_(density_kg_m3), mu_m_(mu_mass_m2_kg) {
        if (rho_ <= 0) throw std::invalid_argument("density must be positive");
    }
    // Fraction of a narrow photon beam transmitted through thickness x (m)
    double transmission(double x) const { return std::exp(-mu_m_ * rho_ * x); }
private:
    double rho_;
    double mu_m_;
};

int main() {
    Material lead(11340.0, 0.0071);   // approximate mass attenuation coefficient near 1 MeV, m^2/kg
    for (double cm : {1.0, 2.0, 5.0})
        std::cout << cm << " cm Pb: " << lead.transmission(cm / 100.0) << "\n";
}
```

Mark member functions that don't change the object `const`. Initialize members in the initializer list (the part after
the `:`), and validate inputs in the constructor so an invalid object can never exist.

## Splitting code into headers and sources

```cpp
// material.hpp: declarations
#pragma once
class Material {
public:
    Material(double rho, double mu_m);
    double transmission(double x) const;
private:
    double rho_, mu_m_;
};
```

```cpp
// material.cpp: definitions
#include "material.hpp"
#include <cmath>
Material::Material(double rho, double mu_m) : rho_(rho), mu_m_(mu_m) {}
double Material::transmission(double x) const { return std::exp(-mu_m_ * rho_ * x); }
```

```cpp
// main.cpp
#include "material.hpp"
#include <iostream>
int main() {
    Material water(1000.0, 0.00707);
    std::cout << "10 cm water: " << water.transmission(0.10) << "\n";
}
```

Compile each `.cpp` separately and link them together: `c++ -std=c++17 main.cpp material.cpp -o shield`. Past a few
files, let CMake do this.

## CMake basics

CMake generates the build system (Makefiles, Ninja, Xcode projects) from one description. A minimal
`CMakeLists.txt` for the three files above:

```cmake
cmake_minimum_required(VERSION 3.16)
project(shield LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()

add_executable(shield main.cpp material.cpp)
target_compile_options(shield PRIVATE -Wall -Wextra)
```

Build out of source, so generated files never mix with your code:

```bash
cmake -S . -B build                         # configure (once)
cmake --build build -j                      # compile
./build/shield
cmake -S . -B build-debug -DCMAKE_BUILD_TYPE=Debug   # separate debug build
```

Libraries such as Geant4 ship a CMake package, so using one is usually two lines:
`find_package(Geant4 REQUIRED)` and `target_link_libraries(myapp PRIVATE ${Geant4_LIBRARIES})`.

## Debugging

Build with debug info and no optimization, then run under a debugger (`lldb` on macOS, `gdb` on Linux):

```bash
c++ -std=c++17 -g -O0 main.cpp material.cpp -o shield
lldb ./shield
(lldb) breakpoint set --name Material::transmission
(lldb) run
(lldb) frame variable          # print local variables
(lldb) bt                      # backtrace: how did we get here?
(lldb) next / step / continue
```

The sanitizers find memory bugs that otherwise show up as random wrong numbers:

```bash
c++ -std=c++17 -g -O1 -fsanitize=address,undefined main.cpp material.cpp -o shield_asan
./shield_asan     # reports out-of-bounds access, use-after-free, integer overflow, ...
```

## Common pitfalls

- **Integer division.** `1 / 2` is `0`. Write `1.0 / 2.0`, or cast one operand to `double`.
- **Uninitialized variables.** `double sum;` contains garbage. Always write `double sum = 0.0;`.
- **Out-of-bounds `[]`.** `v[i]` doesn't check bounds; reading past the end is undefined behavior, not an error.
  Use `.at(i)` while developing or build with `-fsanitize=address`.
- **Dangling references.** Never return a reference or pointer to a local variable, and be careful holding a pointer
  into a `std::vector` across a `push_back` (which may reallocate and move the elements).
- **Signed/unsigned mixing.** `v.size()` is unsigned; `v.size() - 1` on an empty vector wraps to a huge number.
- **Accidental copies.** `for (auto x : big_objects)` copies each element. Use `for (const auto& x : big_objects)`.
- **Header include order bugs.** Every header should `#include` what it uses and start with `#pragma once`.
- **Benchmarking a debug build.** `-O0` code can be 10x slower than `-O2`. Time release builds only.

[← Code](/cs/)
