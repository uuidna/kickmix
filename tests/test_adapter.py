# SPDX-License-Identifier: CC-BY-NC-ND-4.0
"""The kickmix adapter passes a circuit through: the .kmx text kickmix itself writes is what the service receives."""

from __future__ import annotations

import io
import os
import sys
import types
import unittest

from _stub import Stub

try:
    import kickmix  # the real library, when it is installed

    REAL = True
except ImportError:
    REAL = False

    class _Circuit:
        """A stand-in with the two things the adapter relies on, as kickmix's API reference states them:
        `Circuit(circuit_text)` and `to_file(path_or_file, format='kmx')`. It is not kickmix and parses nothing."""

        formats: list = []

        def __init__(self, circuit_text: str = ""):
            self._lines = [line.strip() for line in circuit_text.splitlines() if line.strip()]

        def to_file(self, path, format="kmx"):
            _Circuit.formats.append(format)
            path.write("".join(line + "\n" for line in self._lines))

    kickmix = types.ModuleType("kickmix")
    kickmix.Circuit = _Circuit
    sys.modules["kickmix"] = kickmix

from kickmix_qpu import run

INCREMENT = """
    CCX q0 q1 q2
    CX q0 q1
    X q0
"""


def written(circuit) -> str:
    """The circuit as kickmix writes it in its text format."""
    out = io.StringIO()
    circuit.to_file(out, format="kmx")
    return out.getvalue()


class Adapter(unittest.TestCase):
    def test_sends_kmx_text_and_returns_reply_unchanged(self):
        circuit = kickmix.Circuit(INCREMENT)
        reply = {"structuredContent": {"format": "kickmix", "instructions": 3}, "_meta": {"proof": {"answer": {"address": "a"}}}}
        with Stub(reply) as stub:
            got = run(circuit, endpoint=stub.url, referrer="a")
        self.assertEqual(
            stub.requests[0]["params"],
            {"name": "circuit", "arguments": {"referrer": "a", "kickmix": written(circuit)}},
        )
        self.assertIn("CCX q0 q1 q2", stub.requests[0]["params"]["arguments"]["kickmix"])
        self.assertEqual(got, reply)

    def test_native_argument_wins_over_param_of_same_name(self):
        circuit = kickmix.Circuit(INCREMENT)
        with Stub() as stub:
            run(circuit, endpoint=stub.url, kickmix="other")
        self.assertEqual(stub.requests[0]["params"]["arguments"], {"kickmix": written(circuit)})

    def test_rejects_non_circuit_before_any_request(self):
        with Stub() as stub:
            with self.assertRaises(TypeError):
                run("X q0", endpoint=stub.url)
        self.assertEqual(stub.requests, [])

    @unittest.skipIf(REAL, "the stand-in records the format it was asked for; the real library does not")
    def test_asks_kickmix_for_its_text_format(self):
        kickmix.Circuit.formats.clear()
        with Stub() as stub:
            run(kickmix.Circuit(INCREMENT), endpoint=stub.url)
        self.assertEqual(kickmix.Circuit.formats, ["kmx"])

    @unittest.skipUnless(REAL, "needs the kickmix library, which is built from quantumlib/Qualtran and needs Python 3.10")
    def test_what_is_sent_reads_back_as_the_same_circuit(self):
        circuit = kickmix.Circuit(INCREMENT)
        with Stub() as stub:
            run(circuit, endpoint=stub.url)
        self.assertEqual(kickmix.Circuit(stub.requests[0]["params"]["arguments"]["kickmix"]), circuit)

    @unittest.skipUnless(os.environ.get("QPU_LIVE") == "1", "set QPU_LIVE=1 to call the live service")
    def test_live(self):
        self.assertIn("structuredContent", run(kickmix.Circuit(INCREMENT)))


if __name__ == "__main__":
    unittest.main()
