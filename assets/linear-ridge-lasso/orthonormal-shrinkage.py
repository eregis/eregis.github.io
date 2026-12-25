"""
Least squares, ridge, and lasso under an orthonormal design (X^T X = I_p),
for "Ridge Regression and Lasso Explained".

With an orthonormal design each coefficient is estimated on its own, as a
function of the least-squares coefficient z = beta_LS_j:

    least squares   z
    ridge           z / (1 + lambda)          -> scales, never reaches 0
    lasso           S_{lambda/2}(z)           -> subtracts lambda/2, and is
                                                 exactly 0 for |z| <= lambda/2

The shaded band is the interval |z| <= lambda/2 that lasso sets to zero.
lambda = 2 makes the band width 2 and the ridge slope 1/3.

Output: assets/linear-ridge-lasso/orthonormal-shrinkage.png
"""
import numpy as np
import matplotlib.pyplot as plt

# --- palette (LS / ridge / lasso, shared across this post's figures) -----
BLUE = "#2166ac"    # least squares
RED = "#b2182b"     # ridge
AMBER = "#c66a12"   # lasso
AXIS = "#999999"
TEXT = "#333333"
MUTED = "#6b6b6b"

LAMBDA = 2.0
Z_MAX = 3.0


def soft_threshold(z, gamma):
    return np.sign(z) * np.maximum(np.abs(z) - gamma, 0.0)


z = np.linspace(-Z_MAX, Z_MAX, 601)
curves = [
    ('least squares', z, BLUE),
    ('ridge', z / (1 + LAMBDA), RED),
    ('lasso', soft_threshold(z, LAMBDA / 2), AMBER),
]

fig, ax = plt.subplots(figsize=(6.5, 6))

ax.axvspan(-LAMBDA / 2, LAMBDA / 2, color=AMBER, alpha=0.10, linewidth=0,
           zorder=0)
ax.axhline(0, color=AXIS, linewidth=0.8, zorder=1)
ax.axvline(0, color=AXIS, linewidth=0.8, zorder=1)

for label, est, color in curves:
    ax.plot(z, est, color=color, linewidth=2, zorder=3)
    ax.annotate(label, xy=(z[-1], est[-1]), xytext=(6, 0),
                textcoords='offset points', fontsize=12, color=TEXT,
                va='center', ha='left', annotation_clip=False)

ax.text(0, -2.55, r'$|\hat{\beta}_{\mathrm{LS},j}| \leq \lambda/2$',
        fontsize=11.5, color=MUTED, ha='center', va='center')
ax.text(-Z_MAX + 0.15, Z_MAX - 0.2, rf'$X^\top X = I_p, \;\; \lambda = {LAMBDA:.0f}$',
        fontsize=12, color=TEXT, ha='left', va='top')

ax.set_xlabel(r'Least-squares coefficient $\hat{\beta}_{\mathrm{LS},j}$',
              fontsize=13)
ax.set_ylabel(r'Estimate $\hat{\beta}_j$', fontsize=13)
ax.set_xlim(-Z_MAX, Z_MAX)
ax.set_ylim(-Z_MAX, Z_MAX)
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('assets/linear-ridge-lasso/orthonormal-shrinkage.png',
            dpi=150, bbox_inches='tight')
