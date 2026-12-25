import numpy as np


def independence_report(joint, tol=1e-9):
  joint = np.asarray(joint, dtype=float)

  # 1-D marginals
  p0 = joint.sum(axis=(1, 2))
  p1 = joint.sum(axis=(0, 2))
  p2 = joint.sum(axis=(0, 1))

  # 2-D marginals
  p01 = joint.sum(axis=2)
  p02 = joint.sum(axis=1)
  p12 = joint.sum(axis=0)

  # Pairwise independence: p(x_i, x_j) == p(x_i) * p(x_j)
  ind_0_1 = bool(np.allclose(p01, np.outer(p0, p1), atol=tol, rtol=0))
  ind_0_2 = bool(np.allclose(p02, np.outer(p0, p2), atol=tol, rtol=0))
  ind_1_2 = bool(np.allclose(p12, np.outer(p1, p2), atol=tol, rtol=0))

  # Conditional independence: p(x_i, x_j, x_k) * p(x_k) == p(x_i, x_k) * p(x_j, x_k)
  # (Multiplying through by p(x_k) avoids division-by-zero when p(x_k) == 0)
  cond_0_1_2 = bool(
      np.allclose(
          joint * p2[None, None, :],
          p02[:, None, :] * p12[None, :, :],
          atol=tol,
          rtol=0,
      )
  )
  cond_0_2_1 = bool(
      np.allclose(
          joint * p1[None, :, None],
          p01[:, :, None] * p12[None, :, :],
          atol=tol,
          rtol=0,
      )
  )
  cond_1_2_0 = bool(
      np.allclose(
          joint * p0[:, None, None],
          p01[:, :, None] * p02[:, None, :],
          atol=tol,
          rtol=0,
      )
  )

  # Mutual independence: p(x0, x1, x2) == p(x0) * p(x1) * p(x2)
  mutual = bool(
      np.allclose(
          joint,
          p0[:, None, None] * p1[None, :, None] * p2[None, None, :],
          atol=tol,
          rtol=0,
      )
  )

  return {
      "0_1": ind_0_1,
      "0_2": ind_0_2,
      "1_2": ind_1_2,
      "0_1|2": cond_0_1_2,
      "0_2|1": cond_0_2_1,
      "1_2|0": cond_1_2_0,
      "mutual": mutual,
  }
