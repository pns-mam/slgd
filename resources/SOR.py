import numpy as np
import matplotlib.pyplot as plt
from GS_jacobi_sparse import (generate_sparse_tridiagonal_matrix,
                              gauss_seidel_sparse_with_error,
                              spectral_radius, plot_errors)


def sor_sparse_with_error(A, b, x0, x_exact, omega, tol=1e-7, max_iter=100000):
    """
    Args:
        A, b, x0, x_exact, tol, max_iter: As in gauss_seidel_sparse_with_error.
        omega: Relaxation parameter (float).

    Returns:
        x, iterations, errors: As in gauss_seidel_sparse_with_error.
    """
    n = A.shape[0]
    value, column, row_start = A.data, A.indices, A.indptr
    d = A.diagonal()
    x = x0.copy()
    errors = []
    for k in range(max_iter):
        # TODO 1: one SOR iteration, using the three CSR lists
        raise NotImplementedError("TODO 1")
        error = np.linalg.norm(x - x_exact, ord=np.inf)
        errors.append(error)
        if error < tol:
            break
    return x, k + 1, errors


def sor_preconditioner(A, omega):
    """
    Args:
        A: Matrix (numpy array).
        omega: Relaxation parameter (float).

    Returns:
        C: The SOR preconditioner (numpy array).
    """
    # TODO 2
    raise NotImplementedError("TODO 2")
    return C


if __name__ == "__main__":
    n = 20
    omega = 1.6
    A_sparse, A_dense, b = generate_sparse_tridiagonal_matrix(n)
    x0 = np.zeros(n)
    x_exact = np.linalg.solve(A_dense, b)

    x_gs, iter_gs, errors_gs = gauss_seidel_sparse_with_error(A_sparse, b, x0, x_exact)
    x_sor, iter_sor, errors_sor = sor_sparse_with_error(A_sparse, b, x0, x_exact, omega)
    print(f"Gauss-Seidel: {iter_gs} iterations, error {errors_gs[-1]:.2e}")
    print(f"SOR (omega = {omega}): {iter_sor} iterations, error {errors_sor[-1]:.2e}")
    print(f"Spectral radius of SOR: {spectral_radius(A_dense, sor_preconditioner(A_dense, omega)):.4f}")
    plot_errors([errors_gs, errors_sor], ["Gauss-Seidel", f"SOR ({omega})"])

    # TODO 3: your own tests (see the slides)