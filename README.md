# Spec-Driven Development — a runnable example

A tiny URL shortener that demonstrates **Spec-Driven Development (SDD)**:
the specification is written first and is the single source of truth. The
implementation and the tests are derived from it.

Companion article on Dev.to by **Sergio Colque Ponce**.

## The idea

```
spec/openapi.yaml   ->   the contract (written FIRST)
src/shortener.py    ->   implementation derived from the contract
tests/              ->   tests that load the spec and check the code obeys it
.github/            ->   CI that validates the spec + runs the tests on every push
```

If the code drifts away from the contract, the contract tests fail and the
build turns red. The spec is enforced, not just documented.

## Run the tests

```bash
pip install -r requirements.txt
pytest -v
```

## Validate the spec on its own

```bash
python -c "import yaml; from openapi_spec_validator import validate; validate(yaml.safe_load(open('spec/openapi.yaml')))"
```

Continuous Integration runs both steps automatically via GitHub Actions
(`.github/workflows/ci.yml`).
