# citation-format-validator

Pure-Python validator and normalizer for **DOI**, **arXiv**, and **HTTP(S)** source references — zero external dependencies.

## Usage

```python
from citation_format_validator import classify_and_validate

res = classify_and_validate("doi:10.7788/9783412523718.59")
# CitationCheck(kind='doi', valid=True, normalized='https://doi.org/10.7788/9783412523718.59', reason='ok')
```

## Run tests

```bash
pytest -q
```

MIT License · Copyright (c) 2026 Jurassic Science Ltd
