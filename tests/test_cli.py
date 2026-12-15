"""Tests for gh_achievements_lab.cli."""

import json

from gh_achievements_lab.cli import list_achievements, main, run_preflight


def test_list_achievements_contains_primary_three() -> None:
    names = {ach.name for ach in list_achievements()}
    assert {"Quickdraw", "YOLO", "Pull Shark"}.issubset(names)


def test_cli_list_exits_zero(capsys) -> None:
    code = main(["list"])
    captured = capsys.readouterr()
    assert code == 0
    assert "Quickdraw" in captured.out
    assert "YOLO" in captured.out
    assert "Pull Shark" in captured.out


def test_run_preflight_keys() -> None:
    checks = run_preflight()
    assert set(checks.keys()) == {"git_available", "gh_available", "inside_git_repo"}
    assert isinstance(checks["git_available"], bool)


def test_cli_check_found_and_not_found(capsys) -> None:
    assert main(["check", "quickdraw"]) == 0
    assert "Quickdraw:" in capsys.readouterr().out
    assert main(["check", "nonexistent"]) == 1


def test_cli_list_json_output(capsys) -> None:
    assert main(["list", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert isinstance(data, list)
    assert any(item["name"] == "Quickdraw" for item in data)
