# Verification — bond-die_another_day

Run these checks from a clean checkout:

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` |
| Manuscript sources | `uv run python scripts/z_generate_manuscript_variables.py` resolves numbered sections. The manuscript tests compare their order with `config.yaml` |
| Documentation | `docs/` pages and local links resolve |
| Versioning | version `2026.12.29` is consistent across metadata files |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
