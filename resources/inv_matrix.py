import time
import numpy as np
import matplotlib.pyplot as plt


def solve_with_inverse(n):
    A = np.random.rand(n, n)
    b = np.random.rand(n)

    start_time = time.perf_counter()
    A_inv = np.linalg.inv(A)      # step 1: compute the inverse
    x = A_inv @ b                 # step 2: multiply by b
    elapsed_time = time.perf_counter() - start_time

    memory = A.nbytes / 1e6       # n*n numbers, 8 bytes each
    return elapsed_time, memory


matrix_sizes = [500, 1000, 2000, 3000, 4000, 5000, 10000]
times = []
memories = []

print("     n    time (s)   memory of A (MB)")
for n in matrix_sizes:
    elapsed_time, memory = solve_with_inverse(n)
    times.append(elapsed_time)
    memories.append(memory)
    print(f"{n:6d}  {elapsed_time:10.3f}  {memory:17.0f}")

# Plot the time and the memory as functions of n
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(matrix_sizes, times, "o-", color="tab:blue")
ax1.set_title("Time to compute the inverse and x")
ax1.set_xlabel("n")
ax1.set_ylabel("time (s)")

ax2.plot(matrix_sizes, memories, "o-", color="tab:blue")
ax2.set_title("Memory to store A")
ax2.set_xlabel("n")
ax2.set_ylabel("memory (MB)")

for ax in (ax1, ax2):
    ax.set_xlim(left=0)
    ax.set_ylim(bottom=0)
    ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig("inv_matrix.png", dpi=150)
plt.show()