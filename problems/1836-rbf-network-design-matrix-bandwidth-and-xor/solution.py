import numpy as np


def rbf_design(X, centers, sigma):
    X = np.asarray(X, dtype=float)
    centers = np.asarray(centers, dtype=float)

    if X.ndim == 1:
        X = X[:, None]
    if centers.ndim == 1:
        centers = centers[:, None]

    # Pairwise squared Euclidean distance: shape (N, M)
    sq_dists = np.sum((X[:, None, :] - centers[None, :, :]) ** 2, axis=-1)
    K = np.exp(-sq_dists / (2.0 * sigma**2))

    # Prepend a bias column of ones: shape (N, M + 1)
    bias = np.ones((X.shape[0], 1), dtype=float)
    return np.concatenate([bias, K], axis=1)


def rbf_fit(X, y, centers, sigma, lam, task, n_newton=20):
    Phi = rbf_design(X, centers, sigma)
    y = np.asarray(y, dtype=float)
    n_features = Phi.shape[1]

    # Regularization matrix (do not penalize the bias term at index 0)
    reg = lam * np.eye(n_features)
    reg[0, 0] = 0.0

    if task == "reg":
        A = Phi.T @ Phi + reg
        b = Phi.T @ y
        return np.linalg.solve(A, b)

    elif task == "clf":
        w = np.zeros(n_features, dtype=float)
        for _ in range(n_newton):
            z = Phi @ w
            # Numerically stable sigmoid
            p = 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))

            grad = Phi.T @ (p - y) + reg @ w
            S = p * (1.0 - p)
            H = (Phi.T * S) @ Phi + reg

            step = np.linalg.solve(H, grad)
            w -= step
            if np.linalg.norm(step) < 1e-8:
                break
        return w

    else:
        raise ValueError(f"Unknown task: {task}")


def rbf_predict(X, centers, sigma, w, task):
    Phi = rbf_design(X, centers, sigma)
    scores = Phi @ w

    if task == "reg":
        return scores
    elif task == "clf":
        probs = 1.0 / (1.0 + np.exp(-np.clip(scores, -500, 500)))
        return probs
    else:
        raise ValueError(f"Unknown task: {task}")
