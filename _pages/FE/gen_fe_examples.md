---
layout: page
title: FE General Examples
permalink: /general_fe_examples/
description: Worked unit-conversion examples for the FE exam, covering lbm versus lbf, g_c, weight and energy in SI and US customary units.
mathjax: true
---

I have broken my examples down by domain. These are unit-conversion warm-ups I worked while
using Lindeburg's FE review manual. The FE uses both SI and US customary units, and mixing up
lbm and lbf is one of the easiest ways to lose points.

### Units

In US customary units, Newton's second law needs the constant
$$g_c = 32.174\ \text{lbm·ft/(lbf·s}^2)$$ (32.2 is fine for the exam) so that the units work out:
$$F = m a / g_c$$. In SI units no constant is needed, since 1 N = 1 kg·m/s².

Example 1.1

Calculate the weight, in lbf, of a 1.0 lbm object in a gravitational field of 27.5 ft/s².

$$ F = \frac{m a}{g_c} = \frac{(1.0\ \text{lbm})(27.5\ \text{ft/s}^2)}{32.2\ \text{lbm·ft/(lbf·s}^2)} = 0.854\ \text{lbf} $$

Example 1.2

A rocket with a mass of 4000 lbm travels at 27,000 ft/s. What is its kinetic energy in ft-lbf?

$$ E_k = \frac{m v^2}{2 g_c} = \frac{(4000\ \text{lbm})(27{,}000\ \text{ft/s})^2}{2\,(32.2\ \text{lbm·ft/(lbf·s}^2))} = 4.53\times10^{10}\ \text{ft-lbf} $$

Example 1.3

A 10 kg block hangs from a cable. What is the tension in the cable?

$$ F = m g = (10\ \text{kg})(9.81\ \text{m/s}^2) = 98.1\ \text{N} $$

Example 1.4

A 10 kg block is raised vertically 3 m. What is the change in potential energy?

$$ \Delta E_p = m g \Delta h = (10\ \text{kg})(9.81\ \text{m/s}^2)(3\ \text{m}) = 294\ \text{N·m} = 294\ \text{J} $$

For more worked examples by topic, see the [FE Resources](/fe_toc/) index.

<h2>JavaScript Can Validate Input</h2>
<p>Please input a number between 1 and 10:</p>
<input id="numb">
<button type="button" onclick="myFunction()">Submit</button>
<p id="demo"></p>
<script>
function myFunction() {
  let x, text;
  x = document.getElementById("numb").value;
  if (isNaN(x) || x < 1 || x > 10) {
    text = "Input not valid";
  } else {
    text = "Input OK";
  }
  document.getElementById("demo").innerHTML = text;
}
</script>

---

[← FE Resources](/fe_toc/)
