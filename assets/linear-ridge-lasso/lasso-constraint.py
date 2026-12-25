"""
Lasso as constrained least squares, for "Ridge Regression and Lasso
Explained". The L1 counterpart of ridge-constraint.py.

Same regression problem and the same window as ridge-constraint.py, in
parameter space (beta_1, beta_2) = (intercept, slope):

    blue ellipses -> contours of the least-squares cost, centred at beta_LS
    amber diamond -> the feasible set |beta_1| + |beta_2| <= t
    amber point   -> beta_lasso, where the smallest contour that reaches the
                     diamond touches it

The budget t equals the radius of the disk in ridge-constraint.png, so the
diamond's corners sit on that circle. Under the same budget the contour that
grazed the disk away from the axes now reaches the diamond first at its top
corner, where beta_1 = 0 exactly. The cost gradient there points well inside
the corner's normal cone (about 20 degrees from either edge normal), so the
contact is at the corner rather than along an edge.

Output: assets/linear-ridge-lasso/lasso-constraint.png
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# --- palette (LS / ridge / lasso, shared across this post's figures) -----
BLUE = "#2166ac"    # least squares
AMBER = "#c66a12"   # lasso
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

# budget: the radius of the ridge disk at lambda = 40 (ridge-constraint.py)
LAMBDA_RIDGE = 40
beta_ridge = np.linalg.solve(A + LAMBDA_RIDGE * np.eye(2), b)
t = np.linalg.norm(beta_ridge)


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


beta_lasso = lasso_on_ball(t)
level_touch = excess_cost(*beta_lasso)

# window shared with ridge-constraint.py
level_max = max(level_touch, excess_cost(*beta_ridge))
half = np.sqrt(level_max * np.diag(np.linalg.inv(A)))
pad = 0.15
b1 = np.linspace(min(-t, beta_ls[0] - half[0]) - pad,
                 beta_ls[0] + half[0] + pad, 500)
b2 = np.linspace(min(-t, beta_ls[1] - half[1]) - pad,
                 beta_ls[1] + half[1] + pad, 500)
B1, B2 = np.meshgrid(b1, b2)
Z = excess_cost(B1, B2)

# --- figure ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 6))

ax.axhline(0, color=AXIS, linewidth=0.8, zorder=1)
ax.axvline(0, color=AXIS, linewidth=0.8, zorder=1)

# feasible set
diamond = [(t, 0), (0, t), (-t, 0), (0, -t)]
ax.add_patch(Polygon(diamond, closed=True, facecolor=AMBER, alpha=0.15,
                     edgecolor='none', zorder=2))
ax.add_patch(Polygon(diamond, closed=True, facecolor='none', edgecolor=AMBER,
                     linewidth=1.8, joinstyle='miter', zorder=3))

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
ax.scatter(*beta_lasso, color=AMBER, s=60, zorder=6,
           edgecolor='white', linewidth=1.0)
ax.annotate(r'$\hat{\beta}_{\mathrm{lasso}}$', xy=beta_lasso,
            xytext=(-8, 4), textcoords='offset points', fontsize=14,
            color=TEXT, ha='right', va='bottom')

ax.text(0, -0.3 * t, r'$|\beta_1| + |\beta_2| \leq t$',
        fontsize=12, color=TEXT, ha='center', va='center')

ax.set_xlabel(r'$\beta_1$ (intercept)', fontsize=13)
ax.set_ylabel(r'$\beta_2$ (slope)', fontsize=13)
ax.set_xlim(b1[0], b1[-1])
ax.set_ylim(b2[0], b2[-1])
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('assets/linear-ridge-lasso/lasso-constraint.png',
            dpi=150, bbox_inches='tight')

g = A @ (beta_ls - beta_lasso)
print('beta_LS =', beta_ls.round(3), ' beta_lasso =', beta_lasso.round(4),
      ' t =', round(t, 3),
      ' gradient angle from vertical (deg) =',
      round(np.degrees(np.arctan2(abs(g[0]), g[1])), 1))
