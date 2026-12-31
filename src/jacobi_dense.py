import numpy as np
import matplotlib.pyplot as plt


def generate_linear_system(n):
  """
  Args:
    n: Dimension of the system.

  Returns:
    A: Matrix of the slides (numpy array).
    b: Random right-hand side vector (numpy array).
  """
  A = np.zeros((n, n))
  for i in range(n):
    # TODO 1: diagonal entry of A
    raise NotImplementedError("TODO 1")
    for j in range(n):
      if i != j:
        A[i, j] = -1

  b = np.random.rand(n)
  return A, b


def jacobi_method(A, b, x0, tol=1e-5, max_iter=1000):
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
    residuals: List of the relative residuals.
  """
  n = A.shape[0]
  x = x0.astype(float)
  residuals = []
  for k in range(max_iter):
    x_new = np.zeros(n)
    for i in range(n):
      # TODO 2: Jacobi formula for x_new[i]
      raise NotImplementedError("TODO 2")
    x = x_new

    # TODO 3: relative residual
    raise NotImplementedError("TODO 3")
    residuals.append(residual)
    if residual <= tol:
      break

  return x, k + 1, residuals


def spectral_radius(A):
  """
  Returns:
    rho: Spectral radius of the Jacobi iteration matrix T.
  """
  # TODO 4: compute T, then rho(T)
  raise NotImplementedError("TODO 4")
  return rho


def plot_residuals(residuals):
  plt.figure(figsize=(8, 6))
  plt.semilogy(range(1, len(residuals) + 1), residuals, marker='o')
  plt.xlabel("Iterations")
  plt.ylabel("Relative residual")
  plt.title("Jacobi method")
  plt.grid(True)
  plt.show()


# Test 1: simple example
A = np.array([[3, -1, 1],
              [-1, 3, -1],
              [1, -1, 3]])
b = np.array([1, 1, 1])
x_jacobi, iterations, residuals = jacobi_method(A, b, np.zeros(3))
print("Test 1")
print(f"  Jacobi solution: {x_jacobi}")
print(f"  Direct solution: {np.linalg.solve(A, b)}")

# Test 2: system of the slides
n = 10
A, b = generate_linear_system(n)
x_jacobi, iterations, residuals = jacobi_method(A, b, np.zeros(n))
x_exact = np.linalg.solve(A, b)
print(f"Test 2: n = {n}")
print(f"  Spectral radius: {spectral_radius(A):.4f}")
print(f"  Iterations: {iterations}")
print(f"  Relative residual: {residuals[-1]:.2e}")
print(f"  Norm of the error: {np.linalg.norm(x_jacobi - x_exact):.2e}")
plot_residuals(residuals)