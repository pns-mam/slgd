import time
import numpy as np
import scipy.sparse as sparse
from scipy.sparse import csr_matrix


def generate_corrected_sparse_tridiagonal_matrix(n, diagonal_value=5.0, off_diagonal_value=1.0):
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
    # TODO 1: the three COO lists of the matrix: values, rows, cols
    raise NotImplementedError("TODO 1")
    A_sparse = csr_matrix((values, (rows, cols)), shape=(n, n))

    # TODO 2: the same matrix as a numpy array, with a for loop
    raise NotImplementedError("TODO 2")

    b = np.random.rand(n)
    return A_sparse, A_dense, b


def csr_product(value, column, row_start, x):
    """
    Args:
        value, column, row_start: The three CSR lists of a matrix A.
        x: Vector (numpy array).

    Returns:
        y: The product A x (numpy array).
    """
    n = len(row_start) - 1
    y = np.zeros(n)
    # TODO 3: compute y = A x, using only the three lists
    raise NotImplementedError("TODO 3")
    return y


def jacobi_dense(A, b, x0, tol=1e-5, max_iter=1000):
    """
    Args:
        A: Matrix (numpy array).
        b: Right-hand side vector (numpy array).
        x0: Initial guess (numpy array).
        tol: Tolerance on the relative residual.
        max_iter: Maximum number of iterations.

    Returns:
        x: Approximate solution.
        iterations: Number of iterations performed.
        time_taken: Time taken (in seconds).
    """
    start_time = time.perf_counter()
    x = x0.copy()
    d = np.diag(A)          # diagonal of A (a vector)
    L_U = np.diag(d) - A    # L + U
    for k in range(max_iter):
        # TODO 4: one Jacobi iteration, in matrix form (no loop on i)
        raise NotImplementedError("TODO 4")
        if np.linalg.norm(b - A @ x) <= tol * np.linalg.norm(b):
            break
    time_taken = time.perf_counter() - start_time
    return x, k + 1, time_taken


def jacobi_sparse(A, b, x0, tol=1e-5, max_iter=1000):
    """
    Same as jacobi_dense, but A is a csr_matrix.
    """
    # TODO 5: the same method; all the matrices must stay sparse
    raise NotImplementedError("TODO 5")
    return x, k + 1, time_taken


# Test 1: small matrix
A_sparse, A_dense, b = generate_corrected_sparse_tridiagonal_matrix(5)
print("Test 1")
print(A_dense)
print("Value:    ", A_sparse.data)
print("Column:   ", A_sparse.indices)
print("Row start:", A_sparse.indptr)
print("Same matrix: ", np.allclose(A_sparse.toarray(), A_dense))
y = csr_product(A_sparse.data, A_sparse.indices, A_sparse.indptr, b)
print("Same product:", np.allclose(y, A_dense @ b))

# Test 2: dense and sparse Jacobi
n = 1000
A_sparse, A_dense, b = generate_corrected_sparse_tridiagonal_matrix(n)
x0 = np.zeros(n)
x_dense, iter_dense, time_dense = jacobi_dense(A_dense, b, x0)
x_sparse, iter_sparse, time_sparse = jacobi_sparse(A_sparse, b, x0)
memory_dense = A_dense.nbytes
memory_sparse = A_sparse.data.nbytes + A_sparse.indices.nbytes + A_sparse.indptr.nbytes
print(f"Test 2: n = {n}")
print(f"  Dense:  {iter_dense} iterations, {time_dense:.5f} s, {memory_dense / 1e6:.3f} MB")
print(f"  Sparse: {iter_sparse} iterations, {time_sparse:.5f} s, {memory_sparse / 1e6:.3f} MB")

# TODO 6: your own tests
#   a) Check that x_dense and x_sparse are correct.
#   b) Change n. Compare the iterations, the time and the memory.
#   c) Change the values on the diagonals. When does Jacobi become slow?
#   d) Use a full matrix (no zeros). Is sparse storage still useful?
#   e) Solve a system with n = 1 000 000.