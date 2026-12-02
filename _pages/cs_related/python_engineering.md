---
layout: page
title: Python for Engineers
permalink: /python_engineering/
description: A working engineer's guide to NumPy, SciPy, Matplotlib and pandas for lab data, curve fitting, simulation and reproducible environments.
mathjax: true
---

Most of the Python I write is in service of an experiment: read a file from a data logger, clean it up, fit a model,
make a plot that goes into a paper. This page collects the patterns that make that workflow fast and the mistakes that
make it quietly wrong. Every snippet below runs as-is with Python 3.10+ and the packages in the next section.

**Contents:** [Environments](#reproducible-environments) · [NumPy](#numpy-think-in-arrays) ·
[pandas](#pandas-for-tabular-lab-data) · [Curve fitting](#fitting-experimental-data) ·
[ODEs](#simulating-a-system-with-solve_ivp) · [FFT](#finding-a-frequency-with-the-fft) ·
[Plotting](#plots-for-reports-and-papers) · [Units](#handling-units) · [Pitfalls](#common-pitfalls)

## Reproducible environments

Give every project its own virtual environment. It keeps one project's package upgrades from breaking another, and it
lets a collaborator (or you, in two years) rebuild the exact setup.

```bash
python3 -m venv .venv              # create the environment in the project folder
source .venv/bin/activate          # macOS/Linux; on Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install numpy scipy matplotlib pandas
python -m pip freeze > requirements.txt   # record exact versions
```

Later, or on another machine:

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements.txt
```

Add `.venv/` to `.gitignore`; commit `requirements.txt`. Use `python -m pip` rather than bare `pip` so you are sure
the packages go into the interpreter you are actually running.

## NumPy: think in arrays

The single biggest speedup in scientific Python is replacing Python loops with whole-array operations. NumPy runs the
loop in compiled code.

```python
import numpy as np

t = np.linspace(0.0, 1.0, 1_000_001)    # 1 s sampled at ~1 MHz
f = 50.0                                 # Hz

# Loop version (slow, shown only for comparison):
# y = [np.sin(2*np.pi*f*ti) for ti in t]

# Vectorized version: one call, runs in C
y = np.sin(2 * np.pi * f * t)
rms = np.sqrt(np.mean(y**2))
print(f"RMS of a unit sine: {rms:.4f}")   # ~0.7071
```

**Broadcasting** lets arrays of different shapes combine without copying. A common use is evaluating a function over
a grid of two parameters:

```python
import numpy as np

lengths = np.array([0.1, 0.2, 0.5])          # m, shape (3,)
loads = np.array([10.0, 20.0, 50.0, 100.0])  # N, shape (4,)

# Cantilever tip deflection d = F L^3 / (3 E I) for every (L, F) pair
E = 200e9        # Pa, steel
I = 1e-10        # m^4
d = loads[np.newaxis, :] * lengths[:, np.newaxis]**3 / (3 * E * I)
print(d.shape)   # (3, 4): rows are lengths, columns are loads
print(d * 1e3)   # mm
```

**Views versus copies.** Slicing returns a *view* onto the same memory. Changing the slice changes the original:

```python
import numpy as np

a = np.arange(5)
b = a[1:4]        # view
b[0] = 99
print(a)          # [ 0 99  2  3  4]  -- a changed too

c = a[1:4].copy() # independent copy
c[0] = -1
print(a)          # unchanged
```

**Boolean masks** are the clean way to filter data:

```python
import numpy as np

temps = np.array([21.3, 21.4, -999.0, 21.6, 85.0, 21.5])  # -999 = sensor dropout
valid = (temps > -50) & (temps < 60)       # use & and |, not 'and'/'or'
print(temps[valid].mean())
```

## pandas for tabular lab data

pandas is the right tool once data has named columns, mixed types or timestamps. Here a small CSV stands in for a
file exported from a test rig (in practice: `pd.read_csv("run_042.csv")`).

```python
import io
import pandas as pd

csv = io.StringIO("""trial,load_N,displacement_mm
1,0,0.00
1,10,0.21
1,20,0.43
2,0,0.01
2,10,0.20
2,20,0.41
3,0,0.00
3,10,0.22
3,20,0.44
""")
df = pd.read_csv(csv)

# Mean and standard deviation of displacement at each load across trials
summary = (df.groupby("load_N")["displacement_mm"]
             .agg(["mean", "std", "count"])
             .reset_index())
print(summary)

# Stiffness per trial from a straight-line fit (slope of load vs displacement)
import numpy as np
for trial, g in df.groupby("trial"):
    k = np.polyfit(g["displacement_mm"], g["load_N"], 1)[0]
    print(f"trial {trial}: k = {k:.1f} N/mm")
```

Timestamps from data loggers deserve proper parsing, which unlocks resampling:

```python
import pandas as pd
import numpy as np

idx = pd.date_range("2024-05-01 09:00", periods=600, freq="s")   # 10 min at 1 Hz
df = pd.DataFrame({"pressure_kPa": 101.3 + 0.05 * np.random.default_rng(0).standard_normal(600)},
                  index=idx)
per_minute = df.resample("1min").mean()
print(per_minute.head(3))
```

With a real file: `pd.read_csv(path, parse_dates=["time"], index_col="time")`.

## Fitting experimental data

`scipy.optimize.curve_fit` does nonlinear least squares. Always give it a reasonable starting guess `p0`, pass your
measurement uncertainties as `sigma`, and read parameter uncertainties from the covariance matrix.

```python
import numpy as np
from scipy.optimize import curve_fit

def decay(t, A, tau, c):
    """Exponential decay with an offset, e.g. a cooling curve or a detector count rate."""
    return A * np.exp(-t / tau) + c

# Synthetic "measurement": true A=5, tau=2.0, c=0.5, with noise of known size
rng = np.random.default_rng(42)
t = np.linspace(0, 10, 40)
sigma = 0.08 * np.ones_like(t)
y = decay(t, 5.0, 2.0, 0.5) + rng.normal(0, sigma)

p0 = [y[0] - y[-1], 1.0, y[-1]]          # rough guesses read off the data
popt, pcov = curve_fit(decay, t, y, p0=p0, sigma=sigma, absolute_sigma=True)
perr = np.sqrt(np.diag(pcov))

for name, val, err in zip(["A", "tau", "c"], popt, perr):
    print(f"{name} = {val:.3f} +/- {err:.3f}")

# Goodness of fit: reduced chi-squared should be close to 1
resid = (y - decay(t, *popt)) / sigma
chi2_red = np.sum(resid**2) / (len(t) - len(popt))
print(f"reduced chi^2 = {chi2_red:.2f}")
```

The reduced chi-squared is

$$
\chi^2_\nu = \frac{1}{N - p} \sum_{i=1}^{N} \left( \frac{y_i - f(x_i;\,\hat\theta)}{\sigma_i} \right)^2
$$

with $$N$$ data points and $$p$$ fitted parameters. Much larger than 1 means the model or the error bars are wrong; much
smaller than 1 usually means the error bars are overestimated.

For straight lines, `np.polyfit(x, y, 1, cov=True)` returns the slope, intercept and their covariance in one call:

```python
import numpy as np

x = np.array([0, 1, 2, 3, 4, 5], dtype=float)
y = np.array([0.1, 2.1, 3.9, 6.2, 7.9, 10.1])
coef, cov = np.polyfit(x, y, 1, cov=True)
slope, intercept = coef
print(f"slope = {slope:.3f} +/- {np.sqrt(cov[0, 0]):.3f}")
```

## Simulating a system with solve_ivp

Many engineering models are ordinary differential equations. Rewrite higher-order equations as a first-order system
and hand them to `scipy.integrate.solve_ivp`. A damped mass-spring:
$$m\ddot{x} + c\dot{x} + kx = 0$$, with state $$[x, v]$$.

```python
import numpy as np
from scipy.integrate import solve_ivp

m, c, k = 1.0, 0.4, 25.0          # kg, N*s/m, N/m

def rhs(t, state):
    x, v = state
    return [v, -(c * v + k * x) / m]

sol = solve_ivp(rhs, t_span=(0, 10), y0=[0.01, 0.0],
                t_eval=np.linspace(0, 10, 1001), rtol=1e-8, atol=1e-10)

x = sol.y[0]
wd = np.sqrt(k / m - (c / (2 * m))**2)     # damped natural frequency
print(f"solver status: {sol.message}")
print(f"expected period: {2*np.pi/wd:.3f} s")
print(f"amplitude after 10 s: {np.abs(x[-200:]).max()*1e3:.3f} mm")
```

Use `t_eval` to get output at fixed times, and tighten `rtol`/`atol` when the defaults (1e-3, 1e-6) are too loose for
your problem. For stiff systems (widely separated time scales, e.g. chemical kinetics or thermal networks) pass
`method="BDF"` or `"Radau"`.

## Finding a frequency with the FFT

```python
import numpy as np

fs = 1000.0                                   # sample rate, Hz
t = np.arange(0, 2.0, 1 / fs)                 # 2 s of data
rng = np.random.default_rng(1)
signal = 0.7 * np.sin(2 * np.pi * 37.0 * t) + 0.3 * rng.standard_normal(t.size)

window = np.hanning(t.size)                   # reduce spectral leakage
spectrum = np.abs(np.fft.rfft(signal * window))
freqs = np.fft.rfftfreq(t.size, d=1 / fs)

peak = freqs[np.argmax(spectrum[1:]) + 1]     # skip the DC bin
print(f"dominant frequency: {peak:.1f} Hz")   # ~37 Hz
print(f"frequency resolution: {freqs[1]:.2f} Hz")
```

Frequency resolution is `fs / N`, i.e. one over the record length. Longer records give finer resolution; a higher
sample rate only raises the maximum (Nyquist) frequency `fs / 2`.

## Plots for reports and papers

Use the object-oriented interface (`fig, ax = plt.subplots()`) so multi-panel figures stay manageable, label every
axis with units, and save vector formats for papers.

```python
import matplotlib
matplotlib.use("Agg")              # no display needed; remove for interactive use
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 5, 20)
y = 2.0 * x + 1.0 + np.random.default_rng(3).normal(0, 0.5, x.size)
yerr = 0.5 * np.ones_like(x)
coef = np.polyfit(x, y, 1)

fig, ax = plt.subplots(figsize=(4, 3), constrained_layout=True)
ax.errorbar(x, y, yerr=yerr, fmt="o", ms=3, capsize=2, label="measured")
ax.plot(x, np.polyval(coef, x), "-", label=f"fit: {coef[0]:.2f}x + {coef[1]:.2f}")
ax.set_xlabel("Load (N)")
ax.set_ylabel("Extension (mm)")
ax.legend(frameon=False)
fig.savefig("extension_vs_load.pdf")    # vector, for LaTeX
fig.savefig("extension_vs_load.png", dpi=300)
print("saved")
```

## Handling units

Python has no built-in unit checking, so unit bugs are silent. Two practical defenses:

1. **Convert to SI at the boundary** (when reading files) and work in SI everywhere inside. Put the unit in the
   variable name when it isn't SI: `pressure_psi`, `temp_C`.
2. **Use a units library** like [pint](https://pint.readthedocs.io/) for calculations where mistakes are costly. It
   raises an error when you add incompatible quantities.

```python
# python -m pip install pint
import pint

ureg = pint.UnitRegistry()
Q_ = ureg.Quantity

force = Q_(250, "lbf")
area = Q_(0.5, "inch**2")
stress = (force / area).to("MPa")
print(f"{stress:.2f~P}")          # 3.45 MPa

try:
    force + area
except pint.DimensionalityError as e:
    print("caught:", e)
```

Strip units (`stress.to("Pa").magnitude`) before passing arrays into SciPy routines, which expect plain numbers.

## Common pitfalls

- **Integer arrays.** `np.array([1, 2, 3])` is an integer array; assigning `0.5` into it silently truncates to `0`.
  Create float arrays explicitly with `dtype=float` or by writing `1.0`.
- **Mutable default arguments.** `def f(data=[])` shares one list across every call. Use `data=None` and create the
  list inside.
- **`and`/`or` on arrays.** They raise "truth value of an array is ambiguous". Use `&`, `|`, `~` with parentheses
  around each comparison.
- **Fits that "work" but are wrong.** `curve_fit` happily converges to a local minimum from a bad `p0`. Plot the fit
  over the data and look at the residuals every time.
- **Forgetting `absolute_sigma=True`** when your `sigma` values are real measurement uncertainties. Without it,
  SciPy rescales the covariance by the reduced chi-squared.
- **Random numbers.** Use `rng = np.random.default_rng(seed)` and pass `rng` around, so results are reproducible and
  independent streams don't collide.
- **Comparing floats with `==`.** Use `np.isclose` / `np.allclose` with a tolerance that matches the physics.
- **Notebook state.** Jupyter cells run out of order hide bugs. Before trusting a result, restart the kernel and run
  all cells top to bottom, or move the analysis into a `.py` script.

See also: [C++ essentials](/cpp_essentials/) for when Python is too slow, and [PyQt5 GUIs](/pyqt_gui/) for turning a
script into a tool other people can use.

[← Code](/cs/)
