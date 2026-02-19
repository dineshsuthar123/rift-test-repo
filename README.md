# RIFT 2026 Test Repository

This repository contains **intentional Python bugs** for testing the RIFT 2026 Autonomous CI/CD Healing Agent.

## Bug Types Included

| Type | Count | Examples |
|------|-------|---------|
| IMPORT | 5 | Unused imports (os, json, sys, re, datetime, collections) |
| LOGIC | 8+ | Wrong operators, wrong return values, off-by-one errors |
| LINTING | 5+ | Unused imports detected by ruff |

## Expected Test Failures

- `test_add` — returns `a - b` instead of `a + b`
- `test_subtract` — returns `a + b` instead of `a - b`
- `test_power` — initializes result to `0` instead of `1`
- `test_reverse_string` — returns string unchanged
- `test_capitalize_words` — lowercases instead of capitalizing
- `test_find_max` — finds minimum instead of maximum
- `test_remove_duplicates` — inverted logic
- `test_chunk_list` — step=1 instead of step=size
- `test_merge_sorted` — sorts descending instead of ascending
- And more...

## Running Tests

```bash
pip install -r requirements.txt
pytest -v
```
