import numpy as np
import scipy.sparse as sparse
from scipy.sparse import csr_matrix
import matplotlib.pyplot as plt


def generate_simple_sparse_tridiagonal_matrix(n, diagonal_value=10.0, off_diagonal_value=4.0):
    """
    Args:
        n: Dimension of the system.
        diagonal_value: Value on the diagonal.
        off_diagonal_value: Value on the upper and lower diagonals.

    Returns:
        A_sparse: Tridiagonal matrix (csr_matrix).
        A_dense: The same matrix (numpy array).
        b: Random right-hand side vector (numpy array).
    """
    # TODO 1
    raise NotImplementedError("TODO 1")
    return A_sparse, A_dense, b


def generate_sparse_tridiagonal_matrix(n):
    """
    Finite difference matrix of -u'' on [0, 1], with u(0) = u(1) = 0.

    Args:
        n: Dimension of the system (n + 1 subintervals).

    Returns:
        A_sparse, A_dense, b: As in the function above.
    """
    # TODO 2
    raise NotImplementedError("TODO 2")


def jacobi_sparse_with_error(A, b, x0, x_exact, tol=1e-7, max_iter=100000):
    """
    Args:
        A: Matrix (csr_matrix).
        b: Right-hand side vector (numpy array).
        x0: Initial guess (numpy array).
        x_exact: Exact solution (numpy array).
        tol: Stop when the error is smaller than tol.
        max_iter: Maximum number of iterations.

    Returns:
        x: Approximate solution.
        iterations: Number of iterations performed.
        errors: List of the errors ||x - x_exact|| (largest component).
    """
    x = x0.copy()
    d = A.diagonal()
    L_U = csr_matrix(sparse.diags(d) - A)    # L + U
    errors = []
    for k in range(max_iter):
        # TODO 3: one Jacobi iteration
        raise NotImplementedError("TODO 3")
        error = np.linalg.norm(x - x_exact, ord=np.inf)
        errors.append(error)
        if error < tol:
            break
    return x, k + 1, errors


def gauss_seidel_sparse_with_error(A, b, x0, x_exact, tol=1e-7, max_iter=100000):
    """
    Same inputs and outputs as jacobi_sparse_with_error.
    """
    n = A.shape[0]
    value, column, row_start = A.data, A.indices, A.indptr
    d = A.diagonal()
    x = x0.copy()
    errors = []
    for k in range(max_iter):
        # TODO 4: one Gauss-Seidel iteration, using the three CSR lists
        raise NotImplementedError("TODO 4")
        error = np.linalg.norm(x - x_exact, ord=np.inf)
        errors.append(error)
        if error < tol:
            break
    return x, k + 1, errors


def spectral_radius(A, C):
    """
    Args:
        A: Matrix (numpy array).
        C: Preconditioner (numpy array).

    Returns:
        rho: Spectral radius of the iteration matrix T.
    """
    # TODO 5
    raise NotImplementedError("TODO 5")
    return rho


def plot_errors(errors_list, names):
    """
    Plots the error of each method, with a log scale for the error.
    """
    # TODO 6
    raise NotImplementedError("TODO 6")


if __name__ == "__main__":
    n = 20
    A_sparse, A_dense, b = generate_sparse_tridiagonal_matrix(n)
    x0 = np.zeros(n)
    x_exact = np.linalg.solve(A_dense, b)

    x_jacobi, iter_jacobi, errors_jacobi = jacobi_sparse_with_error(A_sparse, b, x0, x_exact)
    x_gs, iter_gs, errors_gs = gauss_seidel_sparse_with_error(A_sparse, b, x0, x_exact)
    print(f"Jacobi:       {iter_jacobi} iterations, error {errors_jacobi[-1]:.2e}")
    print(f"Gauss-Seidel: {iter_gs} iterations, error {errors_gs[-1]:.2e}")
    plot_errors([errors_jacobi, errors_gs], ["Jacobi", "Gauss-Seidel"])

    # TODO 7: your own tests (see the slides)