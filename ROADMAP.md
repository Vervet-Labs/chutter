# Roadmap

The live roadmap is the [Chutter project board](https://github.com/orgs/Vervet-Labs/projects/1), organized by [milestone](https://github.com/Vervet-Labs/chutter/milestones). Each large item is tracked by an issue labelled [`epic`](https://github.com/Vervet-Labs/chutter/issues?q=is%3Aissue+label%3Aepic).

## Planned

- **[v0.1](https://github.com/Vervet-Labs/chutter/milestone/1): read infrastructure** — [epic #5](https://github.com/Vervet-Labs/chutter/issues/5)
  - one resource model for resources, identities, permissions and network exposure
  - Terraform (AWS provider) and Kubernetes manifests parsed into that model
- **[v0.2](https://github.com/Vervet-Labs/chutter/milestone/2): find exploitable attack paths** — [epic #6](https://github.com/Vervet-Labs/chutter/issues/6)
  - Trivy and Checkov findings mapped to resources
  - attack graph, path search and scoring, one alert per path
- **[v0.3](https://github.com/Vervet-Labs/chutter/milestone/3): run in CI** — [epic #7](https://github.com/Vervet-Labs/chutter/issues/7)
  - SARIF and Markdown reports
  - `chutter-action` GitHub Action
  - first PyPI release

## How the roadmap is maintained

- Every planned item is an issue on the project board, with the milestone of the release it targets.
- Maintainers review the milestones at each minor release and update this file.
- New items or changes of priority go through [GitHub Discussions](https://github.com/Vervet-Labs/chutter/discussions), following the RFC process in [GOVERNANCE.md](GOVERNANCE.md).
