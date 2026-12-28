from citation_format_validator import classify_and_validate, validate_arxiv, validate_doi, validate_url


def test_validate_doi_normalizes_variants():
    assert validate_doi("doi:10.7788/9783412523718.59.").normalized == "https://doi.org/10.7788/9783412523718.59"
    assert validate_doi("https://dx.doi.org/10.1038/s41586-020-2649-2").valid is True
    assert validate_doi("not-a-doi").valid is False


def test_validate_arxiv_normalizes_variants():
    assert validate_arxiv("arXiv:2301.00001v2").normalized == "https://arxiv.org/abs/2301.00001v2"
    assert validate_arxiv("https://arxiv.org/pdf/2301.00001.pdf").normalized == "https://arxiv.org/abs/2301.00001"
    assert validate_arxiv("23.1").valid is False


def test_validate_url_and_classify():
    assert validate_url("https://ki-ara.com").valid is True
    assert validate_url("javascript:alert(1)").valid is False
    assert classify_and_validate("10.1000/182").kind == "doi"
    assert classify_and_validate("2301.00001").kind == "arxiv"
    assert classify_and_validate("https://example.org/paper").kind == "url"
    assert classify_and_validate("").valid is False
