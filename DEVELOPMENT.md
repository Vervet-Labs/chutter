# Development

## Prerequisites

- Python 3.12 or later
- Git, with your commits signed off (`git commit -s`)
- [pre-commit](https://pre-commit.com/) (installed with the dev dependencies)

## Setup

```bash
git clone https://github.com/Vervet-Labs/chutter
cd chutter
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pre-commit install
```

`pre-commit install` refuses to run when `core.hooksPath` is set, as in the core team setup.
Skip it in that case: the team hooks already run pre-commit on every commit.

## Everyday commands

| Task | Command |
| --- | --- |
| Run the tests with coverage | `pytest` |
| Lint | `ruff check .` |
| Format | `ruff format .` |
| Run every pre-commit hook | `pre-commit run --all-files` |
| Try the CLI | `chutter scan ./path/to/infra` |

CI runs the same checks on Python 3.12, 3.13 and 3.14.

## Project layout

```
src/chutter/
  cli.py          command-line entry point
tests/            pytest suite
  fixtures/       synthetic infrastructure used by tests (never real infrastructure)
```

The layout will grow with the roadmap: parsers (Terraform, Kubernetes), the resource model, the attack graph and the reporters. Each lives in its own module with its own tests.

## Conventions

- Type hints everywhere; `from __future__ import annotations` at the top of modules.
- No new runtime dependency without discussing it in the pull request: every dependency is attack surface for a security tool. The supply-chain workflow audits vulnerabilities and licenses.
- Test fixtures use generic values only (`example.com`, `123456789012`, `10.0.0.0/16`).

## Releases

Releases are automated by [release-please](https://github.com/googleapis/release-please) from commit messages. Never create a tag by hand. Maintainers merge the release pull request when a version is ready.
