# Governance

Chutter is an open source project run by a small team of maintainers under the [Vervet Labs](https://github.com/Vervet-Labs) organization.

## Mission

Find the attack paths that can actually be exploited in cloud infrastructure, **before** it is deployed, and report each one as a single, precise alert instead of hundreds of isolated warnings.

## Scope

Chutter covers:

- parsing infrastructure-as-code (Terraform for AWS, Kubernetes manifests) into one resource model;
- importing findings from IaC and container scanners (Trivy, Checkov);
- building the attack graph and searching for exploitable paths;
- reporting in CI (SARIF, Markdown, GitHub Action).

Other providers and features can be added through the RFC process below.

## Maintainers

The current maintainers are listed in [MAINTAINERS.md](MAINTAINERS.md). They:

- review and merge pull requests;
- triage issues and plan milestones;
- cut releases;
- lead architectural decisions;
- enforce the [Code of Conduct](https://github.com/Vervet-Labs/.github/blob/main/CODE_OF_CONDUCT.md).

## Decision making

- **Lazy consensus** by default: a proposal (issue, pull request or discussion) is accepted if no maintainer objects within **72 hours**.
- If a maintainer objects and no agreement is found, maintainers **vote**; the majority wins. A tie keeps the current state.
- Decisions are written down: in the pull request or issue that implements them, and in the maintainers' decision log.

## Requests for comments (RFC)

Major changes (new provider, new output format, breaking change to the CLI or the resource model, change to this document) start as an RFC in [GitHub Discussions](https://github.com/Vervet-Labs/chutter/discussions), stay open at least 72 hours, then follow the rules above.

## Becoming a maintainer

External contributions are not open yet. Once they are, anyone can become a maintainer by contributing regularly (code, reviews, docs, triage) and showing good judgment. New maintainers are proposed by a maintainer and approved by a majority of the current maintainers.

Maintainers who step back are moved to an *emeritus* section of [MAINTAINERS.md](MAINTAINERS.md).

## Changes to this document

Changes to this governance require an RFC and the approval of a majority of the maintainers.
