# kickmix adapter for the qpu service

Passes a `kickmix.Circuit` to the qpu service's `circuit` tool, as the `.kmx` text kickmix itself writes, and returns
the service's answer unchanged. It holds no logic of its own: kickmix writes the text, the service reads it.

## Use

```python
import kickmix as km
from kickmix_qpu import run

answer = run(km.Circuit('''
    CCX q0 q1 q2
    CX q0 q1
    X q0
'''))
```

Keyword arguments are forwarded as the tool's own parameters. The endpoint is the `endpoint=` argument, else the
`QPU_MCP_URL` environment variable, else `https://qpu.uuidna.com/api/mcp`. Remote endpoints require `https://` with TLS 1.3 (`ssl.TLSVersion.TLSv1_3`) enforced (CNSA 2.0), while `http://` is permitted only for loopback test stubs (`127.0.0.1`, `localhost`, `::1`). A failed request, or an error from the
service, raises `RuntimeError` carrying the service's message.

The service answers what it read of the circuit: its instructions counted by name, and the qubits, bits and registers
it names. It builds no state and states no cost. A line the kickmix format does not allow comes back as
`invalid_params`, naming the line.

As of 2026-12-08 the service's kickmix reader is on the branch `kickmix-door` of `uuidna/qpu` and is not deployed.
Until it is, the live service does not read the `kickmix` parameter.

## Test

```bash
python -m unittest discover -s tests
```

The tests run against a local stub, so they call nothing outside this machine. With kickmix installed they use it,
and one more test reads the sent text back as the same circuit. Without it they use a stand-in that has the two calls
the adapter makes, `Circuit(text)` and `to_file(file, format='kmx')`, as kickmix's API reference states them; as of
2026-12-08 the tests have only been run that way. kickmix is built from the `kickmix` folder of `quantumlib/Qualtran`
and needs Python 3.10 or newer. `QPU_LIVE=1` adds one call to the live service.

## Licence

This adapter is licensed under CC-BY-NC-ND-4.0 ([LICENSE](LICENSE)). The qpu service, its source and everything it returns
are licensed CC-BY-NC-ND-4.0; calling the service means accepting that licence ([NOTICE](NOTICE)).

## Donate or partner

Donations, and partnerships that apply for grants together with us, go through psg.bg: [psg.bg/grants](https://psg.bg/grants) holds the partnership application. The author can also be supported directly through the links in [.github/FUNDING.yml](.github/FUNDING.yml).
