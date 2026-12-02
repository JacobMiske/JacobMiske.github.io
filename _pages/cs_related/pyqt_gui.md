---
layout: page
title: PyQt5 GUIs for Lab Tools
permalink: /pyqt_gui/
description: How to turn a Python measurement or analysis script into a small desktop GUI with PyQt5, including live plots, timers and background threads.
---

A script is fine when you are the only user. Once a labmate needs to run the rig, a small GUI with a few input
fields, a start button and a live plot saves a lot of explaining. PyQt5 is a mature binding to the Qt toolkit and runs
on Windows, macOS and Linux. Install it with `python -m pip install PyQt5 matplotlib` (inside a
[virtual environment](/python_engineering/#reproducible-environments)).

**Contents:** [Minimal window](#a-minimal-window) · [Signals and slots](#signals-and-slots) ·
[Live plot](#a-live-plot-with-qtimer) · [Threads](#long-tasks-belong-in-a-worker-thread) ·
[Structure](#structuring-a-real-tool) · [Pitfalls](#common-pitfalls)

## A minimal window

```python
import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QFormLayout,
                             QDoubleSpinBox, QPushButton, QLabel)

class SpringCalc(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Spring force")

        self.k = QDoubleSpinBox(suffix=" N/mm", maximum=1e6, value=12.5)
        self.x = QDoubleSpinBox(suffix=" mm", minimum=-1e3, maximum=1e3, value=4.0)
        self.button = QPushButton("Compute")
        self.result = QLabel("-")

        form = QFormLayout()
        form.addRow("Stiffness", self.k)
        form.addRow("Deflection", self.x)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(self.button)
        layout.addWidget(self.result)

        self.button.clicked.connect(self.compute)     # signal -> slot

    def compute(self):
        force = self.k.value() * self.x.value()
        self.result.setText(f"F = {force:.2f} N")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = SpringCalc()
    w.show()
    sys.exit(app.exec_())
```

Three ideas carry most of Qt:

1. **One `QApplication`** per program, and `app.exec_()` starts the *event loop*, which waits for clicks and key
   presses and dispatches them.
2. **Layouts** (`QVBoxLayout`, `QHBoxLayout`, `QFormLayout`, `QGridLayout`) position widgets and handle resizing.
   Avoid absolute pixel positions.
3. **Signals and slots** connect events to your code.

## Signals and slots

Widgets emit *signals* (`clicked`, `valueChanged`, `textChanged`) and you connect them to any callable. You can also
define your own signals, which is how a background task reports back to the GUI.

```python
import sys
from PyQt5.QtCore import QObject, pyqtSignal
from PyQt5.QtWidgets import QApplication, QSlider
from PyQt5.QtCore import Qt

class Thermostat(QObject):
    setpoint_changed = pyqtSignal(float)    # custom signal carrying a float

    def set_setpoint(self, value_c):
        self.setpoint_changed.emit(float(value_c))

app = QApplication(sys.argv)
slider = QSlider(Qt.Horizontal, minimum=15, maximum=30)
t = Thermostat()

slider.valueChanged.connect(t.set_setpoint)                      # built-in signal
t.setpoint_changed.connect(lambda c: print(f"setpoint {c:.1f} C"))  # custom signal

slider.setValue(22)     # triggers both: prints "setpoint 22.0 C"
```

## A live plot with QTimer

`QTimer` calls a function at a fixed interval *from inside the event loop*, so the GUI stays responsive. That is the
right tool for polling a slow instrument (a few readings per second). Matplotlib embeds through its Qt backend.

```python
import sys
from collections import deque

import numpy as np
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure

class FakeThermocouple:
    """Stand-in for a real instrument driver."""
    def __init__(self):
        self.rng = np.random.default_rng()
        self.t = 0.0
    def read(self):
        self.t += 0.1
        return 25 + 5 * (1 - np.exp(-self.t / 5)) + 0.1 * self.rng.standard_normal()

class Monitor(QMainWindow):
    def __init__(self, sensor, interval_ms=100, history=300):
        super().__init__()
        self.setWindowTitle("Temperature monitor")
        self.sensor = sensor
        self.data = deque(maxlen=history)        # rolling buffer

        fig = Figure(figsize=(5, 3), tight_layout=True)
        self.canvas = FigureCanvasQTAgg(fig)
        self.ax = fig.add_subplot()
        self.ax.set_xlabel("Sample")
        self.ax.set_ylabel("Temperature (°C)")
        (self.line,) = self.ax.plot([], [])

        self.toggle = QPushButton("Stop")
        self.toggle.clicked.connect(self.on_toggle)

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addWidget(self.canvas)
        layout.addWidget(self.toggle)
        self.setCentralWidget(central)

        self.timer = QTimer(self, interval=interval_ms)
        self.timer.timeout.connect(self.update_plot)
        self.timer.start()

    def update_plot(self):
        self.data.append(self.sensor.read())
        y = np.fromiter(self.data, float)
        self.line.set_data(np.arange(y.size), y)
        self.ax.relim()
        self.ax.autoscale_view()
        self.canvas.draw_idle()                  # redraw when the event loop is free

    def on_toggle(self):
        if self.timer.isActive():
            self.timer.stop(); self.toggle.setText("Start")
        else:
            self.timer.start(); self.toggle.setText("Stop")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Monitor(FakeThermocouple())
    w.show()
    sys.exit(app.exec_())
```

For plots updating faster than about 20 Hz or with many points, [pyqtgraph](https://www.pyqtgraph.org/) is much
faster than Matplotlib.

## Long tasks belong in a worker thread

Anything that takes more than a fraction of a second (a long fit, a blocking serial read, a stage move) will freeze
the window if it runs in a slot. Move it to a `QThread` and report back through signals. **Only the main thread may
touch widgets**; signals take care of crossing between threads safely.

```python
import sys
import time
from PyQt5.QtCore import QObject, QThread, pyqtSignal
from PyQt5.QtWidgets import QApplication

class SweepWorker(QObject):
    progress = pyqtSignal(int)          # percent complete
    finished = pyqtSignal(list)         # results

    def __init__(self, n_points):
        super().__init__()
        self.n_points = n_points
        self._abort = False

    def run(self):
        results = []
        for i in range(self.n_points):
            if self._abort:
                break
            time.sleep(0.05)            # stand-in for a slow measurement
            results.append(i * i)
            self.progress.emit(int(100 * (i + 1) / self.n_points))
        self.finished.emit(results)

    def abort(self):
        self._abort = True

app = QApplication(sys.argv)

thread = QThread()
worker = SweepWorker(n_points=10)
worker.moveToThread(thread)

thread.started.connect(worker.run)
worker.progress.connect(lambda p: print(f"{p}%"))   # in a GUI: progress_bar.setValue
worker.finished.connect(lambda r: print("done:", r))
worker.finished.connect(thread.quit)
thread.finished.connect(app.quit)

thread.start()
sys.exit(app.exec_())
```

Keep references to `thread` and `worker` (as attributes on your window in a real app). If they are garbage-collected
while running, Qt crashes.

## Structuring a real tool

- **Separate the instrument driver from the GUI.** A plain Python class (`FakeThermocouple` above) that the GUI calls
  can be tested from a script or pytest without any windows, and you can swap in a simulated device when the hardware
  isn't connected.
- **Design layouts in Qt Designer** if the window has many widgets, then load the `.ui` file with
  `uic.loadUi("main.ui", self)`. Keep logic in Python.
- **Save settings** between sessions with `QSettings("MyLab", "MyTool")`, which stores values in the platform's
  normal place.
- **Log to a file**, not just to the screen, with Python's `logging` module. When something goes wrong during an
  overnight run, the log is all you have.
- **Write data incrementally.** Append each reading to a CSV as it arrives, so a crash loses one sample instead of the
  whole run.

## Common pitfalls

- **Frozen window.** A slot that runs `time.sleep` or a long loop blocks the event loop. Use `QTimer` or a `QThread`.
- **Updating widgets from a thread.** Calling `label.setText` from a worker thread causes random crashes. Emit a
  signal and update the widget in a slot on the main thread.
- **Lambda in a loop.** `for i in range(3): btn[i].clicked.connect(lambda: f(i))` makes every button call `f(2)`.
  Bind the value: `lambda checked=False, i=i: f(i)`.
- **Widgets vanishing.** A widget with no parent and no Python reference is garbage-collected. Store it on `self` or
  give it a parent.
- **Mixing Qt bindings.** Don't import PyQt5 and PySide or PyQt6 in the same program. Matplotlib picks a backend
  automatically; set `QT_API=pyqt5` if it chooses the wrong one.
- **Forgetting `if __name__ == "__main__":`** makes the module impossible to import for testing without opening a
  window.

[← Code](/cs/)
