# SPDX-License-Identifier: CC-BY-NC-ND-4.0
"""kickmix circuits read and run locally with the upstream kickmix package."""

from __future__ import annotations

from importlib.metadata import version
from typing import Any, Dict, Optional

import kickmix


def run(circuit: kickmix.Circuit, *, seed: Optional[int] = None) -> Dict[str, Any]:
    """Count the circuit's instructions with kickmix and run one shot of it on kickmix.Simulator from all-zero."""
    if not isinstance(circuit, kickmix.Circuit):
        raise TypeError(f"expected a kickmix.Circuit, got {type(circuit).__name__}")
    stats = circuit.operation_statistics()
    sim = kickmix.Simulator(batch_size=1, debug_print=False, seed=seed)
    sim.do(circuit)
    return {
        "format": "kickmix",
        "qubits": circuit.num_qubits,
        "bits": circuit.num_bits,
        "registers": circuit.num_registers,
        "instructions": {name: int(count) for name, count in stats.items()},
        "numInstructions": int(stats.num_instructions),
        "numToffoliLike": int(stats.num_toffoli_like),
        "numTLike": int(stats.num_t_like),
        "reactionDepth": int(circuit.reaction_depth()),
        "qubitValues": [bool(sim.read_across_shots(kickmix.q(i))[0]) for i in range(circuit.num_qubits)],
        "bitValues": [bool(sim.read_across_shots(kickmix.b(i))[0]) for i in range(circuit.num_bits)],
        "seed": seed,
        "kickmix": version("kickmix"),
    }
