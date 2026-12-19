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

> ⚠️ Early development: nothing usable yet.

Chutter reads your infrastructure-as-code (Terraform for AWS, Kubernetes manifests) together with findings from scanners such as Trivy and Checkov, and builds a **graph of exploitable attack paths**. Instead of hundreds of isolated warnings, you get one precise alert per path an attacker could actually take, in CI, before anything is deployed.

## Install

```bash
pip install chutter
```

## Usage

```bash
chutter scan ./infra
```

## Contributing

See [CONTRIBUTING.md](https://github.com/Vervet-Labs/.github/blob/main/CONTRIBUTING.md). Security issues: [SECURITY.md](https://github.com/Vervet-Labs/.github/blob/main/SECURITY.md).

## License

[Apache-2.0](LICENSE) © Vervet Labs
