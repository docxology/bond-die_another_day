# ICARUS API index

The [`die_another_day` package](../../src/die_another_day/__init__.py)
exports six domain modules and their main helpers. The domain models work
independently of the mission protocol. Each module below links to its full
signatures, optional parameters and result types.

## Domain modules

| Module | Entry point | Inputs and result |
| --- | --- | --- |
| [`identity_detection`](../../src/die_another_day/identity_detection.py) | `estimate_profile(samples, *, ridge=1e-6)` | A sample matrix gives a `BiometricProfile` for scoring observations. |
| [`sequence_identity`](../../src/die_another_day/sequence_identity.py) | `verify_identity(reference, probe, *, k=9, match_jaccard=0.9, cluster_min=12)` | Two strings give a `SequenceVerdict`. |
| [`ice_ops`](../../src/die_another_day/ice_ops.py) | `plan_briefing(**inputs)` | Keyword arguments for temperatures, cooling, team size and duration give an `IceOpsPlan`. |
| [`hypothermia`](../../src/die_another_day/hypothermia.py) | `plan_cold_water_rescue(**inputs)` | Water temperature, mass, insulation, distance and speed give a `ColdWaterRescuePlan`. |
| [`ice_structure`](../../src/die_another_day/ice_structure.py) | `ice_structure_plan(**inputs)` | Ice thickness, load and temperature difference give an `IceStructurePlan`. |
| [`orbital_mirror`](../../src/die_another_day/orbital_mirror.py) | `plan_pass(**inputs)` | Orbit, site and time parameters give a `PassPlan`. |

`**inputs` denotes named arguments. For example, a structural assessment can be
run directly, without constructing a mission or writing files.

```python
from die_another_day import ice_structure_plan

assessment = ice_structure_plan(thickness_cm=50.0, load_tons=1.0, delta_t_c=4.0)
print(assessment)
```

[`mission_results.run_all_concepts(config, *, seed=MISSION_SEED)`](../../src/die_another_day/mission_results.py)
runs the six models once and returns a `ConceptResults` record. Supply the
mapping from `manuscript_variables.load_manuscript_config()`, which reads the
[packaged runtime inputs](../../src/die_another_day/data/config.yaml).
The [manuscript configuration](../manuscript/config.yaml) lists the sections
for publication.

## MissionProvider

[`die_another_day.mission`](../../src/die_another_day/mission.py) exposes
`MissionProvider()` with `film = "die_another_day"` and the module-level
`ICARUS_GADGETS` registry. The phase inputs and results are
`bond_api.protocol` records.

| Bound method | Returns |
| --- | --- |
| `brief() -> MissionBrief` | Objectives, assets and constraints |
| `recon(request: ReconRequest) -> ReconReport` | Findings for the request |
| `plan(brief: MissionBrief) -> MissionPlan` | Ordered steps for the brief |
| `execute(plan: MissionPlan) -> MissionOutcome` | Model results and provenance for a validated plan |
| `debrief(outcome: MissionOutcome) -> Debrief` | Outcome and lessons |

```python
from die_another_day.mission import MissionProvider

provider = MissionProvider()
brief = provider.brief()
print(brief.codename, provider.plan(brief).steps)
```

## Command line

Run from the project root after `uv sync --extra dev`. For example,
`uv run python scripts/recon.py "inventory"` prints the matching findings.
Run the other scripts with the same `uv run python` prefix.

| Script | Arguments and output |
| --- | --- |
| [`00_preflight.py`](../../scripts/00_preflight.py) | Print package identity and protocol surface. |
| [`brief.py`](../../scripts/brief.py) | Print objectives, assets and constraints. |
| [`recon.py`](../../scripts/recon.py) | Optional positional `goal`. Print the findings. |
| [`plan.py`](../../scripts/plan.py) | Print the planned steps. |
| [`execute.py`](../../scripts/execute.py) | Print success and the outcome JSON. |
| [`debrief.py`](../../scripts/debrief.py) | Print success and lessons. |
| [`run_mission.py`](../../scripts/run_mission.py) | Print the complete lifecycle summary and outcome JSON. |
| [`generate_figures.py`](../../scripts/generate_figures.py) | Write the [plots](../../src/die_another_day/figures/plots.py) to `output/figures/`. |
| [`z_generate_manuscript_variables.py`](../../scripts/z_generate_manuscript_variables.py) | Write `output/data/manuscript_variables.json` and the resolved sections in `output/manuscript/`. Override the runtime file with `--config PATH`, the source with `--manuscript-dir DIR` or the output root with `--output-dir DIR`. |
| [`vendor.py`](../../scripts/vendor.py) | `--check` verifies the recorded dependency against its provenance. |

[`manuscript_variables.generate_variables()`](../../src/die_another_day/manuscript_variables.py)
returns the string substitution map. `resolve_manuscript_tree(variables)`
returns the output directory and ordered filenames. Missing tokens fail the
default render. The command's `--allow-draft` option permits incomplete drafts.
