# kickmix adapter

- **Computed by**: the upstream `kickmix` package, locally (`run`: `Circuit.operation_statistics`, `Simulator`); no network call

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

## Test

```bash
python -m unittest discover -s tests   # Python ≥ 3.10 with kickmix installed
```

## Licence

This adapter is licensed under CC-BY-NC-ND-4.0 ([LICENSE](LICENSE)).
