# oracle_and_diffusion.py
from qiskit import QuantumCircuit

def build_oracle(n_qubits: int, targets) -> QuantumCircuit:
    """Phase-flip circuit for marked bitstrings."""
    oracle = QuantumCircuit(n_qubits, name="Oracle")

    for target in targets:
        for i, b in enumerate(target):
            if b == "0":
                oracle.x(i)

        if n_qubits == 1:
            oracle.z(0)
        else:
            oracle.h(n_qubits - 1)
            oracle.mcx(list(range(n_qubits - 1)), n_qubits - 1)
            oracle.h(n_qubits - 1)

        for i, b in enumerate(target):
            if b == "0":
                oracle.x(i)

    return oracle

def build_diffusion(n_qubits: int) -> QuantumCircuit:
    D = QuantumCircuit(n_qubits, name="Diffusion")
    D.h(range(n_qubits))
    D.x(range(n_qubits))

    D.h(n_qubits - 1)
    if n_qubits == 1:
        D.z(0)
    else:
        D.mcx(list(range(n_qubits - 1)), n_qubits - 1)
    D.h(n_qubits - 1)

    D.x(range(n_qubits))
    D.h(range(n_qubits))
    return D
