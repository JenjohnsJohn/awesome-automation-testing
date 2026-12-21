# Awesome Automation Testing

Detect missing boundary cases in a parameterized suite.

## Decision

A handpicked example documents the common case. A boundary table covers each limit and its immediate neighbors. Add fixtures when tests need fresh state.

## Reading path

1. [Parameterize cases](https://docs.pytest.org/en/stable/how-to/parametrize.html)
2. [Isolate fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
3. [Use temporary directories](https://docs.pytest.org/en/stable/how-to/tmp_path.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def uncovered(low, high, tested):
    required = {edge + delta for edge in (low, high) for delta in (-1, 0, 1)}
    return sorted(required.difference(tested))

assert uncovered(0,1,[0,1]) == [-1,2]
assert uncovered(2,2,[1,2,3]) == []
assert uncovered(0,5,[]) == [-1,0,1,4,5,6]
```

## Limitations

Integer inputs with inclusive endpoints. Case presence cannot verify assertion quality. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
