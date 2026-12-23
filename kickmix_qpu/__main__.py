# SPDX-License-Identifier: CC-BY-NC-ND-4.0
"""JSON command line: python -m kickmix_qpu [seed] < circuit.kmx."""

from __future__ import annotations

import json
import sys

import kickmix

from .adapter import run


def main(argv: list[str]) -> int:
    try:
        if len(argv) > 1:
            raise ValueError("usage: python -m kickmix_qpu [seed] < circuit.kmx")
        result = run(kickmix.Circuit(sys.stdin.read()), seed=int(argv[0]) if argv else None)
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
