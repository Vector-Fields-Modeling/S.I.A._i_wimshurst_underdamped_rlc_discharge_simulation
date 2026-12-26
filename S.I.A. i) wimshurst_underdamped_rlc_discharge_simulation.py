import numpy as np
import matplotlib.pyplot as plt

# =====================================================================
# TRANSIENT DISCHARGE SIMULATION IN WIMSHURST MACHINE (50 kV)
# =====================================================================
# This script simulates the natural underdamped oscillatory discharge
# produced by the Leyden jars, stray resistance, and parasitic inductance.
# =====================================================================

V0 = 50000     # Initial machine voltage in Volts (50 kV)

# --- SYSTEM PARAMETERS ---
R = 10.0       # Residual resistance of the loop (Ohms)
L = 2.0e-6     # Parasitic inductance of conductors (2 uH)
C = 100.0e-12  # Capacitance of the Leyden jars (100 pF)

# --- ANALYTICAL FORMULATION ---
alpha = R / (2 * L)
omega0 = 1 / np.sqrt(L * C)
wd = np.sqrt(omega0**2 - alpha**2)

# 3-microsecond simulation window
t = np.linspace(0, 3.0e-6, 1000) 

# Time-dependent voltage equation for the underdamped transient
V = V0 * np.exp(-alpha * t) * (np.cos(wd * t) + (alpha / wd) * np.sin(wd * t))

# --- GRAPHICAL RENDERING ---
plt.rcParams['savefig.dpi'] = 300
plt.figure(figsize=(7, 5), dpi=100)

plt.plot(t * 1e6, V, color='blue', lw=2, label='Underdamped Transient')
plt.axhline(0, color='black', linestyle='-', linewidth=0.5)

plt.title('Underdamped Circuit\n(Destructive oscillatory discharge)')
plt.xlabel('Time ($\mu$s)')
plt.ylabel('Voltage (V)')
plt.xlim(-0.1, 3.1)
plt.ylim(-60000, 60000)
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
