# SPDX-License-Identifier: CC-BY-NC-ND-4.0
"""kickmix to the qpu service: a kickmix.Circuit goes out exactly as kickmix writes it in its text format (.kmx)."""

from __future__ import annotations

import io
from typing import Any, Dict, Optional

import kickmix

from .transport import call


def run(circuit: kickmix.Circuit, *, endpoint: Optional[str] = None, **params: Any) -> Dict[str, Any]:
    """Send the circuit to the service's `circuit` tool and return its answer unchanged.

    kickmix itself writes the text, through `Circuit.to_file` with the format `kmx`. Keyword arguments are forwarded
    as the tool's own parameters.
    """
    if not isinstance(circuit, kickmix.Circuit):
        raise TypeError(f"expected a kickmix.Circuit, got {type(circuit).__name__}")
    text = io.StringIO()
    circuit.to_file(text, format="kmx")
    return call("circuit", {**params, "kickmix": text.getvalue()}, endpoint=endpoint)
