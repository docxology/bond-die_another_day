# Manuscript Status — die_another_day (ICARUS)

Repo type: PROJECT BOND film mission package (`die_another_day` 2026.12.29 — a
deterministic mission-software package for *Die Another Day* (2002), mission
codename **ICARUS**; Python).

Manuscript title: *Die Another Day: ICARUS — Special-Agent Mission Software*.

## Current record

The maintained manuscript source is this directory, `docs/manuscript/`, moved
from the repository root `manuscript/` on 2026-12-11. At revision
`2f0987834d0d129d1a1999fe24d2bf6b9e3b972a` it holds 14 tracked files: the
numbered sections `00_abstract.md` through `99_references.md`,
`references.bib`, `preamble.md`, and the render/editing guides `README.md`,
`AGENTS.md`, and `SYNTAX.md`. The runtime `config.yaml` (paper identity and the
parameters the code reads) now ships as package data at
`src/die_another_day/data/config.yaml`. It is a technical report on the
package's six deterministic concepts and their measured outputs, not a
publication edition.

## Location

`docs/manuscript/` — canonical and maintained. The data-role counterpart is the
generated render tree `output/manuscript/` (written when the render script
runs), which is git-ignored output and never a source copy; this repository has
no `_template_resources/` fixture.

## Evidence boundary

The report is derived from this package's own deterministic computation: every
measured number in the sections is a `{{TOKEN}}` produced by
`src/die_another_day/manuscript_variables.py` from `src/die_another_day/data/config.yaml`
plus the single seeded concept run, and resolved by
`scripts/z_generate_manuscript_variables.py`. No external dataset, survey, or
independent experiment is reported. The evidence for this record is the tracked
`docs/manuscript/` tree and `CITATION.cff` at the revision above; the package's
tests, not this record, are the authority on whether those numbers regenerate.

## Publication boundary

Unpublished and unsubmitted. The citation metadata declares the software
package; no DOI, target venue, edition, or archive record is declared for this
manuscript. Record the edition, venue, and source manifest here before adding
publication sources.
