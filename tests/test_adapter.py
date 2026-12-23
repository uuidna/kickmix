# SPDX-License-Identifier: CC-BY-NC-ND-4.0
"""The kickmix adapter reads and runs a circuit locally with the upstream kickmix package."""

from __future__ import annotations

import importlib.util
import unittest

import kickmix

from kickmix_qpu import run

INCREMENT = """
    CCX q0 q1 q2
    CX q0 q1
    X q0
"""


class Adapter(unittest.TestCase):
    def test_counts_instructions_by_name(self):
        got = run(kickmix.Circuit(INCREMENT))
        self.assertEqual(got["format"], "kickmix")
        self.assertEqual(got["instructions"], {"CCX": 1, "CX": 1, "X": 1})
        self.assertEqual(got["numInstructions"], 3)
        self.assertEqual(got["numToffoliLike"], 1)
        self.assertEqual(got["numTLike"], 0)

    def test_names_qubits_bits_and_registers(self):
        got = run(kickmix.Circuit(INCREMENT))
        self.assertEqual((got["qubits"], got["bits"], got["registers"]), (3, 0, 0))

    def test_runs_the_circuit_from_all_zero(self):
        self.assertEqual(run(kickmix.Circuit(INCREMENT))["qubitValues"], [True, False, False])

    def test_reads_measured_bits_and_is_seeded(self):
        circuit = kickmix.Circuit("X q1\nHMR q0 b0\nCX q1 q2")
        first = run(circuit, seed=9)
        self.assertEqual(first["bits"], 1)
        self.assertEqual(first["qubitValues"], [False, True, True])
        self.assertEqual(len(first["bitValues"]), 1)
        self.assertEqual(first, run(circuit, seed=9))

    def test_rejects_non_circuit(self):
        with self.assertRaises(TypeError):
            run("X q0")

    def test_no_network_client_remains(self):
        self.assertIsNone(importlib.util.find_spec("kickmix_qpu.transport"))
        self.assertIsNone(importlib.util.find_spec("_stub"))


if __name__ == "__main__":
    unittest.main()
