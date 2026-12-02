---
layout: page
title: FE General Questions
permalink: /general_fe_questions/
description: Short multiple-choice warm-up questions on units and algebra for the FE exam, including a self-check answer box.
mathjax: true
---

I have broken these down by domain. They are quick warm-ups I worked while using Lindeburg's
FE review manual. For longer, original mechanical problems see
[FE Mechanical Practice Questions](/mechanical_fe_questions/).

### Units

Problem 1.1

What is a metric ton?

- A: 200 kg
- B: 1000 kg
- C: 2000 kg
- D: 2 kN

Solution: B. A metric ton (tonne) is 1000 kg.

Problem 1.2

What is a kip?

- A: 1000 in-lbf (torque)
- B: 1000 lbm (mass)
- C: 1000 lbf (force)
- D: 1000 psi (pressure)

Solution: C. A kip is a unit of force equal to 1000 lbf.

Problem 1.3

Which SI unit is equivalent to $$\text{kg·m}^2/\text{s}^2$$?

- A: joule
- B: pascal
- C: tesla
- D: watt

Solution: A. Kinetic energy is $$\tfrac{1}{2} m v^2$$, which has units of kg·m²/s² = N·m = J.

### Algebra and Linear Algebra

Problem 5.1

Which of the following is equal to $$\log_8 50$$?

- A: 0
- B: 0.53
- C: 0.79
- D: 1.88

Solution: D. Change the base: $$\log_8 50 = \frac{\log 50}{\log 8} = \frac{1.699}{0.903} = 1.88$$.
Since 50 > 8, the answer must be greater than 1.

### Try it: self-check

Which of the following is equal to $$\log_8 50$$?

- A: 0
- B: 0.53
- C: 0.79
- D: 1.88

Type the letter of your answer and press Submit.

<input id="numb" maxlength="1" size="3" aria-label="Your answer (A to D)">
<button type="button" onclick="resultFunction('numb', 'D')">Submit</button>
<p id="demo"></p>
<script>
function resultFunction(inputId, correctAns) {
  let x, text;
  x = document.getElementById(inputId).value.trim().toUpperCase();
  if (x === correctAns) {
    text = "Correct";
  } else {
    text = "Incorrect";
  }
  document.getElementById("demo").innerHTML = text;
}
</script>

---

[← FE Resources](/fe_toc/)
