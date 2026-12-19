# Contributing to Chutter

Thanks for your interest in Chutter!

> [!NOTE]
> **External contributions are not open yet.** Chutter is in early development and only members of the [Vervet Labs](https://github.com/Vervet-Labs) organization can open issues and pull requests for now. Watch the repository or follow [Discussions](https://github.com/Vervet-Labs/chutter/discussions) to know when this changes.

## Ways to contribute

Once contributions open, help is welcome on:

- parsers for more Terraform resources and Kubernetes objects;
- attack-path rules and test fixtures (synthetic infrastructure only);
- documentation, examples and tutorials;
- bug reports with a minimal reproduction.

## Before you start

- Read the [Code of Conduct](https://github.com/Vervet-Labs/.github/blob/main/CODE_OF_CONDUCT.md) and the [AI policy](AI_POLICY.md).
- Set up your environment with [DEVELOPMENT.md](DEVELOPMENT.md).
- Every change starts from an issue. For a large change, open an RFC in Discussions first (see [GOVERNANCE.md](GOVERNANCE.md)).

## Workflow

1. **Branch** from `main`: `<type>/<issue>-<short-slug>`, e.g. `feat/42-terraform-parser`.
   Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`, `perf`, `build`, `revert`.
2. **Commit small**: one logical step per commit, in English, following [Conventional Commits](https://www.conventionalcommits.org/) (`feat(parser): support Terraform modules`, subject ≤ 72 characters).
3. **Sign off every commit** with `git commit -s` to certify the [Developer Certificate of Origin](DCO). The sign-off must match the commit author.
4. **Open a pull request** to `main`:
   - title in Conventional Commits format;
   - description from the template, with `Closes #<issue>` matching your branch;
   - `type:*` and `area:*` labels are added automatically.
5. **Review**: one approval from a [maintainer](MAINTAINERS.md), all conversations resolved, CI green. Nobody merges without review.
6. **Merge**: maintainers use *Rebase and merge*, so every commit lands on `main` as written.

CI checks all of this on every pull request.

## Reporting bugs and requesting features

Use the issue forms (bug, feature, refactor, documentation). Remove any secret, hostname, IP address or cloud account ID from logs and examples.

## Security

Never report a vulnerability in a public issue: follow the [security policy](https://github.com/Vervet-Labs/.github/blob/main/SECURITY.md).
