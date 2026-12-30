# Versioning and releases

New development uses calendar versions in the form `YYYY.MM.DD` with an
optional numeric revision. The current snapshot is `2026.12.29`. Keep
the version in `pyproject.toml`, the lockfile, `__version__`, the mission
provider, the citation, CodeMeta, Zenodo metadata, both manuscript configs
and the newest versioned changelog heading aligned.

Cite development builds by commit. The [original source](https://github.com/docxology/bond-die_another_day/commit/efafa92d0a2149853ae9d075f558209f4648a444)
records 0.1.0 on August 4, 2026. The [December 26 standards update](../releases/v0.1.0.md)
kept that version. A planned version carries no publication date or deposit.

Before release, regenerate derived documents, run the verification suite
and add release notes under `docs/releases/`. Tag only with maintainer
authorization. Never move or delete tags or minted DOIs.
