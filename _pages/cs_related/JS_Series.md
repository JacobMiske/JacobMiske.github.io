---
layout: page
title: JS Reading
permalink: /jsreading/
description: Notes on JavaScript scope and closures, written while reading Kyle Simpson's You Don't Know JS series, with runnable examples.
---

Notes from reading *Scope & Closures* in Kyle Simpson's *You Don't Know JS* series. JavaScript borrows ideas from
functional languages: functions are values that can be passed around, returned and stored, and that is what makes
closures so central to the language. The examples below are my own and run in Node.js (`node file.js`) or a browser
console.

## Scope: where a name is visible

JavaScript uses **lexical scope**: what a variable name refers to is decided by where the code is *written*, not by
where a function is called from. Each function creates a scope, and with `let` and `const` each `{ }` block does too.
When looking up a name, the engine starts in the innermost scope and walks outward until it finds it.

```javascript
const units = "mm";                 // global scope

function report(value) {            // function scope: value
  const precision = 2;
  if (value > 100) {
    const note = " (over limit)";   // block scope: only visible inside this if
    return value.toFixed(precision) + " " + units + note;
  }
  return value.toFixed(precision) + " " + units;   // 'note' is not visible here
}

console.log(report(12.3456));   // 12.35 mm
console.log(report(150));       // 150.00 mm (over limit)
```

## var, let and const

- `var` is scoped to the whole function (not the block) and is *hoisted*: the declaration moves to the top of the
  function, so the variable exists, as `undefined`, before the line that declares it.
- `let` is block-scoped and can be reassigned.
- `const` is block-scoped and can't be reassigned, though an object it holds can still be modified.

```javascript
function demo() {
  console.log(a);       // undefined: var a is hoisted
  var a = 1;
  // console.log(b);    // would throw ReferenceError: b is in the "temporal dead zone"
  let b = 2;
  const settings = { rate: 10 };
  settings.rate = 20;   // fine: the binding is constant, the object is not
  console.log(a, b, settings.rate);
}
demo();                 // undefined, then 1 2 20
```

Default to `const`, use `let` when a value must change, and avoid `var` in new code.

## Closures

A **closure** is a function that keeps access to the variables of the scope it was created in, even after that scope
has returned. It is how JavaScript gives functions private, persistent state.

```javascript
function makeCounter(start = 0) {
  let count = start;              // private: nothing outside can touch it directly
  return {
    increment() { count += 1; return count; },
    reset()     { count = start; return count; },
  };
}

const hits = makeCounter();
hits.increment();
hits.increment();
console.log(hits.increment());    // 3
console.log(hits.reset());        // 0

const other = makeCounter(10);    // a separate closure with its own count
console.log(other.increment());   // 11
```

A practical use is a *function factory*, such as a unit converter configured once and used many times:

```javascript
function makeConverter(factor, offset = 0) {
  return (x) => x * factor + offset;   // factor and offset are captured
}

const cToF = makeConverter(9 / 5, 32);
const inToMm = makeConverter(25.4);
console.log(cToF(100), inToMm(2));     // 212 50.8
```

## The classic loop bug

Closures capture *variables*, not their values at the moment of capture. With `var` there is only one loop variable
shared by every callback:

```javascript
const withVar = [];
for (var i = 0; i < 3; i++) withVar.push(() => i);
console.log(withVar.map((f) => f()));   // [ 3, 3, 3 ]

const withLet = [];
for (let j = 0; j < 3; j++) withLet.push(() => j);   // let makes a new binding each iteration
console.log(withLet.map((f) => f()));   // [ 0, 1, 2 ]
```

The same trap exists in Python, where lambdas created in a loop also bind late; see the
[PyQt5 pitfalls](/pyqt_gui/#common-pitfalls) for how it shows up with signal connections.

## Modules

Before ES modules, closures were the way to build modules: an immediately invoked function returned an object of
public functions while keeping everything else private. Modern JavaScript has built-in modules (`export` /
`import`), where each file is its own scope, but the closure pattern still shows up in older code:

```javascript
const sensorLog = (function () {
  const readings = [];                      // private
  return {
    add(v) { readings.push(v); },
    mean() { return readings.reduce((s, v) => s + v, 0) / readings.length; },
  };
})();

sensorLog.add(20.5);
sensorLog.add(21.5);
console.log(sensorLog.mean());              // 21
```

## Common pitfalls

- **Accidental globals.** Assigning to an undeclared name (`total = 0`) creates a global in non-strict code. Use
  `"use strict"` or ES modules, which are strict by default.
- **`this` is not lexical.** Unlike variables, `this` depends on how a function is called. Arrow functions are the
  exception: they take `this` from the surrounding scope.
- **Holding large data in closures.** A long-lived closure keeps everything it references alive, which can look like a
  memory leak.

[← Code](/cs/)
