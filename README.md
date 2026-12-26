# Wimshurst RLC Underdamped Discharge Simulation

This component implements a transient electrodynamic simulation of the voltage decay response for a **Wimshurst electrostatic machine** (\(50\text{ kV}\) initial potential). It models the natural, high-frequency underdamped oscillatory discharge produced when Leyden jars discharge through the system's stray resistance and parasitic inductance.

## 📊 Visual Output

The script renders a high-precision 2D plot tracking the high-voltage transient timeline:
* **Underdamped Circuit Curve:** Tracks the rapid, destructive alternating voltage oscillations within a \(3\ \mu\text{s}\) analytical window.
* **System Metrics:** Displays the decaying wave amplitudes starting from the initial \(50\text{ kV}\) threshold down to stabilization.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Evaluates the exact time-dependent voltage equation for an underdamped RLC circuit combining initial machine voltage (\(V_0 = 50,000\text{ V}\)), residual loop resistance (\(R = 10.0\ \Omega\)), parasitic inductance (\(L = 2.0\ \mu\text{H}\)), and Leyden jar capacitance (\(C = 100.0\text{ pF}\)).
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Processes a vectorized, equidistant 1000-point time grid to ensure optimal curve smoothing across the microsecond viewport.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
```bash
pip install numpy matplotlib
```

2. Run the computational simulation script:
```bash
python wimshurst_underdamped_rlc_discharge_simulation.py
```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
