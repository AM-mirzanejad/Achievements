"""CLI utility for GitHub Achievements Lab."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from typing import Sequence


@dataclass(frozen=True)
class Achievement:
    """Represents a GitHub profile achievement."""

    name: str
    requirement: str
    tiers: str


ACHIEVEMENTS: tuple[Achievement, ...] = (
    Achievement(
        name="Quickdraw",
        requirement="Close an issue or pull request within 5 minutes of opening it.",
        tiers="Single tier",
    ),
    Achievement(
        name="YOLO",
        requirement="Merge your own pull request without a code review.",
        tiers="Single tier",
    ),
    Achievement(
        name="Pull Shark",
        requirement="Have pull requests merged into a repository.",
        tiers="2 / 16 / 128 / 1024 (community-reported)",
    ),
    Achievement(
        name="Pair Extraordinaire",
        requirement="Co-author commits in a merged pull request.",
        tiers="1 / 10 / 24 / 48 (community-reported)",
    ),
    Achievement(
        name="Starstruck",
        requirement="Own a repository that receives stars.",
        tiers="16 / 128 / 512 / 4096 (community-reported)",
    ),
    Achievement(
        name="Galaxy Brain",
        requirement="Have answers accepted in GitHub Discussions.",
        tiers="2 / 8 / 16 / 32 (community-reported)",
    ),
)


def list_achievements() -> list[Achievement]:
    """Return all tracked achievements."""
    return list(ACHIEVEMENTS)


def run_preflight() -> dict[str, bool]:
    """Check local git, gh CLI, and repository status."""
    git_ok = shutil.which("git") is not None
    gh_ok = shutil.which("gh") is not None
    in_repo = False
    if git_ok:
        result = subprocess.run(
            ["git", "rev-parse", "--is-inside-work-tree"],
            capture_output=True,
            text=True,
            check=False,
        )
        in_repo = result.returncode == 0 and result.stdout.strip() == "true"
    return {
        "git_available": git_ok,
        "gh_available": gh_ok,
        "inside_git_repo": in_repo,
    }


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="gh-achievements",
        description="GitHub Achievements Lab CLI",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    list_parser = subparsers.add_parser("list", help="List GitHub profile achievements")
    list_parser.add_argument("--json", action="store_true", help="Output as JSON")
    preflight_parser = subparsers.add_parser("preflight", help="Run local environment preflight checks")
    preflight_parser.add_argument("--json", action="store_true", help="Output as JSON")
    check_parser = subparsers.add_parser("check", help="Show details for a specific achievement")
    check_parser.add_argument("name", help="Achievement name (case-insensitive)")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "list":
        achievements = list_achievements()
        if args.json:
            print(json.dumps([asdict(a) for a in achievements], indent=2))
        else:
            for ach in achievements:
                print(f"- {ach.name}: {ach.requirement} [{ach.tiers}]")
        return 0

    if args.command == "preflight":
        checks = run_preflight()
        if args.json:
            print(json.dumps(checks, indent=2))
        else:
            for key, value in checks.items():
                status = "OK" if value else "MISSING"
                print(f"{key}: {status}")
        return 0 if checks["git_available"] else 1

    if args.command == "check":
        target = args.name.strip().lower()
        for ach in list_achievements():
            if ach.name.lower() == target:
                print(f"{ach.name}: {ach.requirement} ({ach.tiers})")
                return 0
        print(f"Unknown achievement: {args.name}", file=sys.stderr)
        return 1

    return 1


if __name__ == "__main__":
    sys.exit(main())
