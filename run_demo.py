# run_demo.py
from math import pi, sqrt, floor
import random
from encode_states import generate_state_space, pick_target_states
from grover_runner import run_grover
from classical_baseline import classical_exhaustive_search
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

random.seed(42)

k = 2                # pseudo corners
n_qubits = 2 * k
states = generate_state_space(k)
targets = pick_target_states(states, 1)

N = 2 ** n_qubits
iters = max(1, min(3, floor((pi / 4) * sqrt(N / len(targets)))))

print(f"n_qubits = {n_qubits}, N={N}, Iter={iters}")
print("Targets:", targets)

qc, counts = run_grover(n_qubits, targets, iters)
print("Measurement Results:", counts)

plot_histogram(counts)
plt.title(f"Grover Histogram (n={n_qubits}, iters={iters})")
plt.show()

checks = classical_exhaustive_search(states, targets)
print(f"Classical checks ~{checks} / N={len(states)}")
print(f"Grover theoretical ~sqrt(N) = {sqrt(N):.1f}")
