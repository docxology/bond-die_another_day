"""Mission lifecycle tests: MissionProvider adapter + protocol integration."""

from __future__ import annotations

from pathlib import Path

import pytest

from bond_api.discovery import load_provider
from bond_api.protocol import MissionPlan, MissionProvider as ProtocolProvider, ReconRequest, Step
from die_another_day.mission import ICARUS_GADGETS, MissionProvider

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"


@pytest.fixture(scope="module")
def provider() -> MissionProvider:
    return MissionProvider()


def test_provider_satisfies_protocol(provider: MissionProvider) -> None:
    assert isinstance(provider, ProtocolProvider)
    assert provider.film == "die_another_day"


def test_brief(provider: MissionProvider) -> None:
    brief = provider.brief()
    assert brief.film == "die_another_day"
    assert brief.codename == "ICARUS"
    assert len(brief.objectives) == 3
    assert len(brief.assets) == 1
    assert len(brief.constraints) == 1


def test_recon(provider: MissionProvider) -> None:
    report = provider.recon(ReconRequest(goal="survey assets"))
    assert len(report.findings) == 6
    assert report.findings[0].label == "goal"


def test_plan(provider: MissionProvider) -> None:
    plan = provider.plan(provider.brief())
    assert len(plan.steps) == 7
    assert [s.name for s in plan.steps] == [
        "identity",
        "sequence",
        "ice_ops",
        "hypothermia",
        "structure",
        "orbital",
        "verify",
    ]


def test_execute(provider: MissionProvider) -> None:
    outcome = provider.execute(provider.plan(provider.brief()))
    results = outcome.results
    assert results["identity"]["replacement_detected"] is True
    assert results["identity"]["genuine_cleared"] is True
    assert results["sequence"]["replacement_suspected"] is True
    assert results["sequence"]["genuine_matched"] is True
    assert results["ice_ops"]["rotation_feasible"] is True
    assert results["hypothermia"]["feasible"] is True
    assert results["ice_structure"]["structurally_safe"] is False
    assert results["orbital_mirror"]["feasible_seconds"] > 0.0
    # success is the conjunction of all six concept verdicts, including the
    # ice-structure verdict: the shipped configuration cracks, so it is False.
    assert outcome.success is False
    assert outcome.success == (
        results["identity"]["replacement_detected"]
        and results["identity"]["genuine_cleared"]
        and results["sequence"]["replacement_suspected"]
        and results["sequence"]["genuine_matched"]
        and results["ice_ops"]["rotation_feasible"]
        and results["hypothermia"]["feasible"]
        and results["ice_structure"]["structurally_safe"]
        and results["orbital_mirror"]["feasible_seconds"] > 0.0
    )
    assert outcome.provenance.seed == 7
    assert outcome.provenance.wall_time_s == 0.0


def test_execute_success_when_ice_structure_is_safe() -> None:
    provider = MissionProvider()
    provider._config["concepts"]["ice_structure"]["delta_t_c"] = 1.0
    outcome = provider.execute(provider.plan(provider.brief()))
    assert outcome.results["ice_structure"]["structurally_safe"] is True
    assert outcome.success is True


def test_execute_rejects_empty_plan(provider: MissionProvider) -> None:
    with pytest.raises(ValueError, match="at least one step"):
        provider.execute(MissionPlan(steps=()))


def test_execute_rejects_unknown_step(provider: MissionProvider) -> None:
    plan = MissionPlan(steps=(Step(name="x", action="y"),))
    with pytest.raises(ValueError, match="unknown mission steps: x"):
        provider.execute(plan)


def test_execute_rejects_incomplete_plan(provider: MissionProvider) -> None:
    plan = MissionPlan(steps=(Step(name="identity", action="detect_replacement"),))
    with pytest.raises(ValueError, match="missing required steps"):
        provider.execute(plan)


def test_execute_reports_steps_actually_executed(provider: MissionProvider) -> None:
    plan = provider.plan(provider.brief())
    with_verify = provider.execute(plan)
    assert with_verify.results["steps_completed"] == 7
    assert with_verify.results["outputs"] == (
        "identity",
        "sequence",
        "ice_ops",
        "hypothermia",
        "structure",
        "orbital",
        "verify",
    )

    without_verify = MissionPlan(steps=tuple(step for step in plan.steps if step.name != "verify"))
    outcome = provider.execute(without_verify)
    assert outcome.results["steps_completed"] == 6
    assert outcome.results["outputs"] == (
        "identity",
        "sequence",
        "ice_ops",
        "hypothermia",
        "structure",
        "orbital",
    )


def test_debrief(provider: MissionProvider) -> None:
    outcome = provider.execute(provider.plan(provider.brief()))
    debrief = provider.debrief(outcome)
    assert len(debrief.lessons) == 6
    assert all(isinstance(lesson, str) and lesson for lesson in debrief.lessons)


def test_mission_deterministic(provider: MissionProvider) -> None:
    plan = provider.plan(provider.brief())
    first = provider.execute(plan)
    second = provider.execute(plan)
    assert first.results == second.results


def test_gadgets_registered() -> None:
    assert "die_another_day" in ICARUS_GADGETS
    assert ICARUS_GADGETS.gadgets_for("die_another_day") == (
        "identity_detection",
        "sequence_identity",
        "ice_ops",
        "hypothermia",
        "ice_structure",
        "orbital_mirror",
    )
    assert callable(ICARUS_GADGETS.lookup("die_another_day", "ice_ops"))
    assert callable(ICARUS_GADGETS.lookup("die_another_day", "hypothermia"))


def test_discovery_by_slug() -> None:
    discovered = load_provider("die_another_day", search_paths=[SRC])
    assert isinstance(discovered, ProtocolProvider)
    assert discovered.film == "die_another_day"
    assert discovered.brief().codename == "ICARUS"
