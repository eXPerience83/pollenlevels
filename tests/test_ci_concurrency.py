"""Protect the active concurrency policy of the required test workflows."""

from pathlib import Path

import pytest
import yaml

WORKFLOWS = ("tests.yml", "ha-minimum-compatibility.yml")
ROOT = Path(__file__).resolve().parents[1] / ".github" / "workflows"
GROUP = (
    "${{ github.workflow }}-${{ github.event_name == 'pull_request' "
    "&& format('pr-{0}', github.event.pull_request.number) "
    "|| format('run-{0}-{1}', github.run_id, github.run_attempt) }}"
)
CANCEL = "${{ github.event_name == 'pull_request' }}"


def assert_concurrency(content: str) -> None:
    """Inspect parsed top-level settings rather than inactive text."""
    concurrency = yaml.safe_load(content)["concurrency"]
    assert concurrency["group"] == GROUP
    assert concurrency["cancel-in-progress"] == CANCEL


@pytest.mark.parametrize("name", WORKFLOWS)
def test_required_workflow_concurrency(name: str) -> None:
    assert_concurrency((ROOT / name).read_text(encoding="utf-8"))


@pytest.mark.parametrize("name", WORKFLOWS)
@pytest.mark.parametrize("expected", (GROUP, CANCEL))
def test_inactive_expressions_do_not_satisfy_contract(name: str, expected: str) -> None:
    content = (ROOT / name).read_text(encoding="utf-8")
    modified = content.replace(expected, "incorrect", 1)
    modified += f'\n# {expected}\nextra-value: "{expected}"\n'
    with pytest.raises(AssertionError):
        assert_concurrency(modified)
