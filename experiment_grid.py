# experiment_grid.py
from math import sqrt
from grover_runner import run_grover

def success_probability(counts, targets):
    shots = sum(counts.values())
    return sum(counts.get(t, 0) for t in targets) / shots

def experiment_grid(states, k, t_values=[1], iter_values=[1,2,3]):
    n_qubits = 2*k
    results = []

    for t in t_values:
        # Pick targets
        targets = states[:t]
        for r in iter_values:
            _, counts = run_grover(n_qubits, targets, iterations=r, shots=1024)
            sp = success_probability(counts, targets)
            results.append((k, n_qubits, t, r, sp))
            print(f"k={k}, n={n_qubits}, t={t}, r={r}, Success={sp:.3f}")

    return results

