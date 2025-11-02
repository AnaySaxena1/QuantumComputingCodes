# encode_states.py
from itertools import product
from typing import List
import random

# Convert orientation to 2-bit string
def encode_orientation_to_bits(o: int) -> str:
    mapping = {0: "00", 1: "01", 2: "10"}
    return mapping[o]

# Convert 2-bit string back to orientation
def decode_bits_to_orientation(bits2: str) -> int:
    mapping = {"00": 0, "01": 1, "10": 2, "11": 0}
    return mapping[bits2]

# Encode full cube-state of k pseudo-corners
def encode_state(orientations: List[int]) -> str:
    return "".join(encode_orientation_to_bits(o) for o in orientations)

def decode_state(bitstr: str) -> List[int]:
    return [decode_bits_to_orientation(bitstr[i:i+2]) for i in range(0, len(bitstr), 2)]

def generate_state_space(k: int, limit_power_of_two=True) -> List[str]:
    """Generate cube orientation states for k pseudo-corners."""
    all_states = []
    for orient_tuple in product([0, 1, 2], repeat=k):
        all_states.append(encode_state(list(orient_tuple)))

    if limit_power_of_two:
        n_qubits = 2 * k
        N = 2 ** n_qubits
        if len(all_states) > N:
            all_states = all_states[:N]
        else:
            pad = N - len(all_states)
            all_states = all_states + all_states[:pad]
    return all_states

def pick_target_states(states: List[str], num_targets: int = 1) -> List[str]:
    """Pick solved + random target states."""
    k = len(states[0]) // 2
    preferred = "00" * k
    targets = []

    if preferred in states:
        targets.append(preferred)

    remaining = [s for s in states if s != preferred]
    random.shuffle(remaining)

    while len(targets) < num_targets and remaining:
        targets.append(remaining.pop())

    return targets
