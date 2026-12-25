"""
Ridge versus least squares on the same data, for "Ridge Regression and Lasso
Explained".

Same regression problem as least-squares-fit.py: x = (1, x), n = 12 points
from y = 0.4 + x. The least-squares line is drawn with the ridge line

    beta_ridge = (X^T X + lambda I)^{-1} X^T Y

at lambda = 40. Ridge pulls both the intercept and the slope toward zero, so
its line sits lower and flatter, closer to y = 0. (For this data set, both
components shrink monotonically along the whole path; that is not true of
every data set, since only the norm of beta_ridge is guaranteed to shrink.)

lambda = 40 is the value drawn as beta_ridge in ridge-constraint.py.

Output: assets/linear-ridge-lasso/ridge-vs-least-squares.png
"""
import numpy as np
import matplotlib.pyplot as plt

# --- palette (LS / ridge / lasso, shared across this post's figures) -----
BLUE = "#2166ac"                              # least squares
RED = "#b2182b"                               # ridge
GREY = "#7f7f7f"                              # data
AXIS = "#222222"   # coordinate axes x = 0, y = 0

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


def ridge(lam):
    return np.linalg.solve(A + lam * np.eye(2), b)


LAMBDA = 40

# --- figure ---------------------------------------------------------------
xs = np.linspace(-1.3, 3.3, 200)
Xs = np.column_stack([np.ones_like(xs), xs])

fig, ax = plt.subplots(figsize=(7, 5))
ax.axhline(0, color=AXIS, linewidth=1.3, zorder=2)
ax.axvline(0, color=AXIS, linewidth=1.3, zorder=2)
ax.scatter(x, Y, color=GREY, alpha=0.6, s=40, zorder=3, label='Data')
ax.plot(xs, Xs @ beta_ls, color=BLUE, linewidth=2, zorder=4,
        label=r'Least squares, $\hat{\beta}_{\mathrm{LS}}$')
ax.plot(xs, Xs @ ridge(LAMBDA), color=RED, linewidth=2, zorder=4,
        label=rf'Ridge, $\hat{{\beta}}_{{\mathrm{{ridge}}}}$ ($\lambda = {LAMBDA}$)')

ax.set_xlabel('$x$', fontsize=13)
ax.set_ylabel('$y$', fontsize=13)
ax.set_xlim(xs[0], xs[-1])
ax.grid(True, alpha=0.3)
ax.legend(fontsize=11, loc='upper left')

plt.tight_layout()
plt.savefig('assets/linear-ridge-lasso/ridge-vs-least-squares.png',
            dpi=150, bbox_inches='tight')

print('beta_LS =', beta_ls.round(3))
print(f'lambda = {LAMBDA}: beta_ridge =', ridge(LAMBDA).round(3))
