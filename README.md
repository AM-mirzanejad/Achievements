# GitHub Achievements Lab

An open-source toolkit and knowledge base for understanding, tracking, and legitimately earning GitHub Profile Achievements.

## Overview

GitHub Profile Achievements highlight specific milestones and collaboration patterns on GitHub. This repository provides:

1. **Accurate Documentation**: A clear breakdown of GitHub Achievements, distinguishing official GitHub behavior from community-reported thresholds.
2. **Python CLI Toolkit (`gh-achievements`)**: A lightweight, zero-dependency Python utility to inspect achievement criteria and run local repository preflight checks.
3. **Clean Engineering Workflows**: Standard issue templates, pull request templates, contribution guidelines, and GitHub Actions CI.

## Achievement Reference

| Achievement | Official / Core Requirement | Community-Reported Thresholds / Tiers |
|---|---|---|
| **Quickdraw** | Close an issue or pull request within 5 minutes of opening it. | Single tier. |
| **YOLO** | Merge your own pull request without a code review. | Single tier. |
| **Pull Shark** | Have pull requests merged into a repository. | Default: 2 PRs, Bronze: 16 PRs, Silver: 128 PRs, Gold: 1024 PRs. |
| **Pair Extraordinaire** | Co-author commits in a merged pull request (`Co-authored-by:`). | Default: 1 PR, Bronze: 10 PRs, Silver: 24 PRs, Gold: 48 PRs. |
| **Starstruck** | Own a repository that receives stars. | Default: 16 stars, Bronze: 128 stars, Silver: 512 stars, Gold: 4096 stars. |
| **Galaxy Brain** | Have answers accepted in GitHub Discussions. | Default: 2 answers, Bronze: 8 answers, Silver: 16 answers, Gold: 32 answers. |

> **Note:** GitHub does not publish all tier thresholds in official documentation. Tier numbers above reflect widely observed community-reported values and may change over time.

See [docs/achievements.md](docs/achievements.md) for detailed criteria and best practices.

## Installation & Usage

```bash
# Clone the repository
git clone git@github.com:AM-mirzanejad/Achievements.git
cd Achievements

# Install in editable mode (optional)
pip install -e .

# Run the CLI directly
PYTHONPATH=src python3 -m gh_achievements_lab.cli list
PYTHONPATH=src python3 -m gh_achievements_lab.cli preflight
```

## Running Tests

```bash
pytest
```

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
