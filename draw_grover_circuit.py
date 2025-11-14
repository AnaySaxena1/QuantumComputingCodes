# draw_grover_circuit.py
# Requires: qiskit, matplotlib
# pip install qiskit matplotlib

from qiskit import QuantumCircuit
import matplotlib.pyplot as plt
import os

# Parameters
n_qubits = 8          # 2 qubits per corner for 4 corners = 8 qubits
iterations = 3        # number of Grover iterations used in the report
out_path = "grover_rubiks_circuit.png"

# Create placeholder oracle and diffuser circuits (named boxes)
oracle = QuantumCircuit(n_qubits, name='Oracle')
oracle_gate = oracle.to_gate()

diffuser = QuantumCircuit(n_qubits, name='Diffuser')
diffuser_gate = diffuser.to_gate()

# Build the main Grover circuit with labeled blocks
qc = QuantumCircuit(n_qubits, n_qubits, name='Grover_Rubiks_8q')

# Initialization: Hadamard on all qubits
qc.h(range(n_qubits))
qc.barrier()

# Grover iterations: Oracle + Diffuser repeated
for i in range(iterations):
    qc.append(oracle_gate, qc.qubits)
    qc.barrier()
    qc.append(diffuser_gate, qc.qubits)
    qc.barrier()

# Measurement
qc.measure(range(n_qubits), range(n_qubits))

# Draw and save the circuit diagram (matplotlib)
fig = qc.draw(output='mpl', fold=-1, idle_wires=False)
fig.set_size_inches(14, 5)   # tweak as needed
fig.savefig(out_path, dpi=300, bbox_inches='tight')
print(f"Saved circuit diagram to: {out_path}")
