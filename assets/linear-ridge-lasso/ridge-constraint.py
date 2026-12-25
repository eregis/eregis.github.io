"""
Ridge regression as constrained least squares, for "Ridge Regression and
Lasso Explained".

Same regression problem as least-squares-fit.py and ridge-vs-least-squares.py,
now drawn in parameter space (beta_1, beta_2) = (intercept, slope):

    blue ellipses -> contours of the least-squares cost, centred at beta_LS
    red disk      -> the feasible set beta^T beta <= t
    red point     -> beta_ridge, where the smallest contour that reaches the
                     disk touches it

The budget t is set to ||beta_ridge||^2 for lambda = 40 (the ridge line in
ridge-vs-least-squares.png), so the touching contour is exactly tangent to
the circle at beta_ridge.

lasso-constraint.py draws the same picture with the L1 ball of the same
radius; both scripts use the same window so the two figures line up.

Output: assets/linear-ridge-lasso/ridge-constraint.png
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# --- palette (LS / ridge / lasso, shared across this post's figures) -----
BLUE = "#2166ac"    # least squares
RED = "#b2182b"     # ridge
AXIS = "#999999"
TEXT = "#333333"

# --- the regression problem (shared with least-squares-fit.py) -----------
rng = np.random.default_rng(197)
N = 12
X_LO, X_HI = -1.0, 3.0
BETA_TRUE = np.array([0.4, 1.0])
NOISE_STD = 0.7

x = rng.uniform(X_LO, X_HI, N)
X = np.column_stack([np.ones(N), x])
Y = X @ BETA_TRUE + rng.normal(0, NOISE_STD, N)

A = X.T @ X
b = X.T @ Y
beta_ls = np.linalg.solve(A, b)

LAMBDA = 40
beta_ridge = np.linalg.solve(A + LAMBDA * np.eye(2), b)
radius = np.linalg.norm(beta_ridge)          # sqrt(t)


def excess_cost(B1, B2):
    """J_LS(beta) - J_LS(beta_LS) = (beta - beta_LS)^T X^T X (beta - beta_LS)."""
    d1, d2 = B1 - beta_ls[0], B2 - beta_ls[1]
    return A[0, 0] * d1**2 + 2 * A[0, 1] * d1 * d2 + A[1, 1] * d2**2


def lasso_on_ball(t):
    """Minimize the least-squares cost over |beta_1| + |beta_2| <= t (exact in
    2D: the minimizer is a corner or the best point on one of the 4 edges)."""
    corners = [np.array(c, float) for c in [(t, 0), (0, t), (-t, 0), (0, -t)]]
    cands = list(corners)
    for k in range(4):
        p, d = corners[k], corners[(k + 1) % 4] - corners[k]
        s = np.clip(d @ A @ (beta_ls - p) / (d @ A @ d), 0, 1)
        cands.append(p + s * d)
    return min(cands, key=lambda c: excess_cost(*c))


level_touch = excess_cost(*beta_ridge)

# window shared with lasso-constraint.py: the disk plus both touching
# ellipses, whose half-extent along axis i is sqrt(level * (A^{-1})_ii)
level_max = max(level_touch, excess_cost(*lasso_on_ball(radius)))
half = np.sqrt(level_max * np.diag(np.linalg.inv(A)))
pad = 0.15
b1 = np.linspace(min(-radius, beta_ls[0] - half[0]) - pad,
                 beta_ls[0] + half[0] + pad, 500)
b2 = np.linspace(min(-radius, beta_ls[1] - half[1]) - pad,
                 beta_ls[1] + half[1] + pad, 500)
B1, B2 = np.meshgrid(b1, b2)
Z = excess_cost(B1, B2)

# --- figure ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 6))

ax.axhline(0, color=AXIS, linewidth=0.8, zorder=1)
ax.axvline(0, color=AXIS, linewidth=0.8, zorder=1)

# feasible set
ax.add_patch(Circle((0, 0), radius, facecolor=RED, alpha=0.15,
                    edgecolor='none', zorder=2))
ax.add_patch(Circle((0, 0), radius, facecolor='none', edgecolor=RED,
                    linewidth=1.8, zorder=3))

# least-squares contours: a few inside the touching one, plus the touching one
inner = level_touch * np.array([0.12, 0.35, 0.65])
ax.contour(B1, B2, Z, levels=inner, colors=BLUE, linewidths=1.0,
           alpha=0.55, zorder=3)
ax.contour(B1, B2, Z, levels=[level_touch], colors=BLUE, linewidths=2.0,
           zorder=4)

# the two estimators
ax.scatter(*beta_ls, color=BLUE, s=60, zorder=5)
ax.annotate(r'$\hat{\beta}_{\mathrm{LS}}$', xy=beta_ls, xytext=(8, 6),
            textcoords='offset points', fontsize=14, color=TEXT)
ax.scatter(*beta_ridge, color=RED, s=60, zorder=6,
           edgecolor='white', linewidth=1.0)
ax.annotate(r'$\hat{\beta}_{\mathrm{ridge}}$', xy=beta_ridge,
            xytext=(2, -13), textcoords='offset points', fontsize=14,
            color=TEXT, ha='left', va='top')

ax.text(-0.5 * radius, -0.5 * radius, r'$\beta^\top \beta \leq t$',
        fontsize=13, color=TEXT, ha='center', va='center')

ax.set_xlabel(r'$\beta_1$ (intercept)', fontsize=13)
ax.set_ylabel(r'$\beta_2$ (slope)', fontsize=13)
ax.set_xlim(b1[0], b1[-1])
ax.set_ylim(b2[0], b2[-1])
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('assets/linear-ridge-lasso/ridge-constraint.png',
            dpi=150, bbox_inches='tight')

print('beta_LS =', beta_ls.round(3), ' beta_ridge =', beta_ridge.round(3),
      ' sqrt(t) =', round(radius, 3))
