"""
The absolute value function and its derivative, for the lasso section of
"Ridge Regression and Lasso Explained".

Top: f(x) = |x|, minimized at x = 0. Bottom: f'(x) = sgn(x), which jumps
from -1 to +1 at x = 0 without ever taking the value 0. The open circles mark
the two one-sided limits at x = 0, where the derivative is undefined.

Output: assets/linear-ridge-lasso/absolute-value.png
"""
import numpy as np
import matplotlib.pyplot as plt

# --- palette (shared across this post's figures) -------------------------
BLUE = "#2166ac"
AXIS = "#999999"

x_neg = np.linspace(-2, 0, 100)
x_pos = np.linspace(0, 2, 100)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 6), sharex=True)

# --- top: |x| ---------------------------------------------------------------
ax1.axhline(0, color=AXIS, linewidth=0.8, zorder=1)
ax1.axvline(0, color=AXIS, linewidth=0.8, zorder=1)
ax1.plot(np.concatenate([x_neg, x_pos]), np.abs(np.concatenate([x_neg, x_pos])),
         color=BLUE, linewidth=2, zorder=3)
ax1.set_ylabel('$f(x) = |x|$', fontsize=13)
ax1.set_ylim(-0.3, 2.2)
ax1.grid(True, alpha=0.3)

# --- bottom: sgn(x), with the jump at 0 left open ----------------------------
ax2.axhline(0, color=AXIS, linewidth=0.8, zorder=1)
ax2.axvline(0, color=AXIS, linewidth=0.8, zorder=1)
ax2.plot(x_neg, -np.ones_like(x_neg), color=BLUE, linewidth=2, zorder=3)
ax2.plot(x_pos, np.ones_like(x_pos), color=BLUE, linewidth=2, zorder=3)
ax2.scatter([0, 0], [-1, 1], s=55, facecolor='white', edgecolor=BLUE,
            linewidth=1.8, zorder=4)
ax2.set_ylabel(r"$f'(x) = \mathrm{sgn}(x)$", fontsize=13)
ax2.set_xlabel('$x$', fontsize=13)
ax2.set_ylim(-1.6, 1.6)
ax2.set_yticks([-1, 0, 1])
ax2.set_xlim(-2, 2)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('assets/linear-ridge-lasso/absolute-value.png',
            dpi=150, bbox_inches='tight')
