"""Pure-Python validator and normalizer for DOI, arXiv, and HTTP(S) citations."""
from __future__ import annotations

import re
from dataclasses import dataclass
from urllib.parse import urlparse

_DOI_RE = re.compile(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)?(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)$", re.IGNORECASE)
_ARXIV_RE = re.compile(r"^(?:https?://arxiv\.org/(?:abs|pdf)/|arXiv:\s*)?(\d{4}\.\d{4,5}(?:v\d+)?)(?:\.pdf)?$", re.IGNORECASE)


@dataclass(frozen=True)
class CitationCheck:
    kind: str  # "doi" | "arxiv" | "url" | "unknown"
    valid: bool
    normalized: str | None
    reason: str


def validate_doi(value: str) -> CitationCheck:
    raw = (value or "").strip().rstrip(".,;")
    match = _DOI_RE.match(raw)
    if not match:
        return CitationCheck(kind="doi", valid=False, normalized=None, reason="invalid_doi_syntax")
    doi = match.group(1)
    return CitationCheck(kind="doi", valid=True, normalized=f"https://doi.org/{doi}", reason="ok")


def validate_arxiv(value: str) -> CitationCheck:
    raw = (value or "").strip().rstrip(".,;")
    match = _ARXIV_RE.match(raw)
    if not match:
        return CitationCheck(kind="arxiv", valid=False, normalized=None, reason="invalid_arxiv_syntax")
    ident = match.group(1)
    return CitationCheck(kind="arxiv", valid=True, normalized=f"https://arxiv.org/abs/{ident}", reason="ok")


def validate_url(value: str) -> CitationCheck:
    raw = (value or "").strip()
    parsed = urlparse(raw)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc or "." not in parsed.netloc:
        return CitationCheck(kind="url", valid=False, normalized=None, reason="invalid_http_url")
    return CitationCheck(kind="url", valid=True, normalized=raw, reason="ok")


def classify_and_validate(reference: str) -> CitationCheck:
    """Automatically detect DOI, arXiv identifier, or HTTP(S) URL and validate it."""
    raw = (reference or "").strip()
    if not raw:
        return CitationCheck(kind="unknown", valid=False, normalized=None, reason="empty_reference")
    doi = validate_doi(raw)
    if doi.valid:
        return doi
    arxiv = validate_arxiv(raw)
    if arxiv.valid:
        return arxiv
    url = validate_url(raw)
    if url.valid:
        return url
    return CitationCheck(kind="unknown", valid=False, normalized=None, reason="unrecognized_citation_format")
