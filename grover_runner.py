# grover_runner.py
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from oracle_and_diffusion import build_oracle, build_diffusion

def run_grover(n_qubits: int, targets, iterations: int, shots: int = 2048):
    oracle = build_oracle(n_qubits, targets)
    diffusion = build_diffusion(n_qubits)

    qc = QuantumCircuit(n_qubits, n_qubits, name="Grover")

    # Superposition
    qc.h(range(n_qubits))

    # Grover iterations
    for _ in range(iterations):
        qc.compose(oracle, inplace=True)
        qc.compose(diffusion, inplace=True)

    # Measure
    qc.measure(range(n_qubits), range(n_qubits))

    # ---- NEW: use AerSimulator and .run(), no assemble() ----
    backend = AerSimulator()
    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=shots)
    result = job.result()
    counts = result.get_counts()

    return qc, counts
