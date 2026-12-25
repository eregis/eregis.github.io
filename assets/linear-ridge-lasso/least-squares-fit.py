"""
Least-squares fit of a line, for the intro of "Ridge Regression and Lasso
Explained".

The model is f(x; beta) = beta^T x with x = (1, x), so beta = (beta_1, beta_2)
is (intercept, slope) and p = 2. n = 12 noisy points from the true line
y = 0.4 + x. The figure shows the data, the true line, and the
least-squares line beta_LS = (X^T X)^{-1} X^T Y.

The same data set (same seed and setup) is used in ridge-vs-least-squares.py,
ridge-constraint.py and lasso-constraint.py, so the four figures show one
regression problem.

Output: assets/linear-ridge-lasso/least-squares-fit.png
"""
import numpy as np
import matplotlib.pyplot as plt

# --- palette (LS / ridge / lasso, shared across this post's figures) -----
BLUE = "#2166ac"    # least squares
GREY = "#7f7f7f"    # data
AXIS = "#222222"   # coordinate axes x = 0, y = 0

# --- the regression problem (shared with the two ridge figures) ----------
rng = np.random.default_rng(197)
N = 12
X_LO, X_HI = -1.0, 3.0
BETA_TRUE = np.array([0.4, 1.0])
NOISE_STD = 0.7

x = rng.uniform(X_LO, X_HI, N)
X = np.column_stack([np.ones(N), x])
Y = X @ BETA_TRUE + rng.normal(0, NOISE_STD, N)

beta_ls = np.linalg.solve(X.T @ X, X.T @ Y)

# --- figure ---------------------------------------------------------------
xs = np.linspace(-1.3, 3.3, 200)
Xs = np.column_stack([np.ones_like(xs), xs])

fig, ax = plt.subplots(figsize=(7, 5))
ax.axhline(0, color=AXIS, linewidth=1.3, zorder=2)
ax.axvline(0, color=AXIS, linewidth=1.3, zorder=2)
ax.scatter(x, Y, color=GREY, alpha=0.6, s=40, zorder=3, label='Data')
ax.plot(xs, Xs @ BETA_TRUE, 'k--', linewidth=1.5, zorder=2,
        label='True line')
ax.plot(xs, Xs @ beta_ls, color=BLUE, linewidth=2, zorder=4,
        label=r'Least squares, $\hat{\beta}_{\mathrm{LS}}$')

ax.set_xlabel('$x$', fontsize=13)
ax.set_ylabel('$y$', fontsize=13)
ax.set_xlim(xs[0], xs[-1])
ax.grid(True, alpha=0.3)
ax.legend(fontsize=11, loc='upper left')

plt.tight_layout()
plt.savefig('assets/linear-ridge-lasso/least-squares-fit.png',
            dpi=150, bbox_inches='tight')

print('beta_LS =', beta_ls.round(3))
