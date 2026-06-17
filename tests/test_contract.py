"""Contract tests.

The spec is the source of truth: these tests load spec/openapi.yaml and
assert that the implementation conforms to it. If the code drifts away from
the contract, the build goes red.
"""

import re
import sys
from pathlib import Path

import jsonschema
import pytest
import yaml
from openapi_spec_validator import validate as validate_openapi

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from shortener import InvalidURLError, shorten  # noqa: E402

SPEC = yaml.safe_load((ROOT / "spec" / "openapi.yaml").read_text())


def schema(name: str) -> dict:
    return SPEC["components"]["schemas"][name]


def test_spec_is_a_valid_openapi_document():
    # The contract itself must be valid before anything else runs.
    validate_openapi(SPEC)


def test_response_conforms_to_the_spec():
    result = shorten("https://upt.edu.pe/admision/2026")
    # The spec drives the assertion: the response MUST match ShortenResponse.
    jsonschema.validate(instance=result, schema=schema("ShortenResponse"))


def test_short_code_matches_the_specified_pattern():
    pattern = schema("ShortenResponse")["properties"]["short_code"]["pattern"]
    result = shorten("https://example.com")
    assert re.fullmatch(pattern, result["short_code"])


def test_invalid_request_is_rejected():
    with pytest.raises(InvalidURLError):
        shorten("")
