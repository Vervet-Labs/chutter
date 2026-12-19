<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/chutter-horizontal-dark.svg">
    <img src="assets/chutter-horizontal.svg" alt="Chutter" width="360">
  </picture>
</p>

<p align="center">
  <b>Shift-left attack-path analysis for cloud infrastructure.</b><br>
  <a href="https://github.com/Vervet-Labs/chutter/actions/workflows/ci.yml"><img src="https://github.com/Vervet-Labs/chutter/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/Vervet-Labs/chutter"><img src="https://api.scorecard.dev/projects/github.com/Vervet-Labs/chutter/badge" alt="OpenSSF Scorecard"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="License"></a>
</p>

> [!WARNING]
> **Early development.** Chutter does not analyze anything yet and is not ready for production. External contributions are not open yet (see [Contributing](#contributing)).

## What it does

Chutter reads your infrastructure-as-code (Terraform for AWS, Kubernetes manifests) together with the findings of scanners such as Trivy and Checkov, and builds a **graph of the attack paths an attacker could actually take**: from an exposed entry point, through misconfigurations and over-permissive identities, to your sensitive resources.

## Why

IaC scanners check each file on its own and report every rule they match. A real project easily gets hundreds of warnings, most of which do not matter, so the dangerous combinations get lost. Chutter connects the findings and reports **one precise alert per exploitable path**, in CI, before anything is deployed.

The name comes from the vervet monkey's *chutter*, one of the distinct alarm calls it uses for each kind of predator.

## Getting started

Chutter is not published on PyPI yet. To try the development version:

```bash
pip install git+https://github.com/Vervet-Labs/chutter
chutter --version
chutter scan ./infra
```

## Roadmap

| Version | Goal |
| --- | --- |
| v0.1 | Read infrastructure: Terraform AWS and Kubernetes in one resource model |
| v0.2 | Find exploitable attack paths from scanner findings |
| v0.3 | Run in CI: SARIF and Markdown reports, GitHub Action, PyPI release |

Details in [ROADMAP.md](ROADMAP.md).

## Getting help

- Questions and ideas: [GitHub Discussions](https://github.com/Vervet-Labs/chutter/discussions).
- Bugs and feature requests: [issues](https://github.com/Vervet-Labs/chutter/issues) (open to organization members for now).
- Security vulnerabilities: **never in a public issue**, see the [security policy](https://github.com/Vervet-Labs/.github/blob/main/SECURITY.md).

## Contributing

External contributions are not open yet. When they are, start with [CONTRIBUTING.md](CONTRIBUTING.md) and [DEVELOPMENT.md](DEVELOPMENT.md).

The project follows a [Code of Conduct](https://github.com/Vervet-Labs/.github/blob/main/CODE_OF_CONDUCT.md), a [governance model](GOVERNANCE.md) and an [AI policy](AI_POLICY.md). Maintainers are listed in [MAINTAINERS.md](MAINTAINERS.md).

## License

[Apache-2.0](LICENSE) © Vervet Labs
