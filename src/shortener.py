"""URL shortener implementation.

Every decision here is dictated by spec/openapi.yaml:
the input shape comes from ShortenRequest, the output shape from
ShortenResponse. If the spec changes, this file (and the tests) change to
match it, not the reverse.
"""

import hashlib


class InvalidURLError(ValueError):
    """Raised when the input violates the ShortenRequest schema."""


def shorten(url: str) -> dict:
    """Create a short code for ``url`` following the /shorten contract.

    Returns a dict matching the ShortenResponse schema:
    a 7-character lowercase hex ``short_code`` plus the ``original_url``.
    """
    if not isinstance(url, str) or not url:
        raise InvalidURLError("url is required and must be a non-empty string")

    short_code = hashlib.sha256(url.encode("utf-8")).hexdigest()[:7]
    return {"original_url": url, "short_code": short_code}
