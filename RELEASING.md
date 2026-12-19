# Releasing

Releases are automated with [release-please](https://github.com/googleapis/release-please).

1. Every merge to `main` updates the release pull request opened by release-please. Its title is `chore(main): release <version>` and its body is the changelog, built from the conventional commits.
2. Merging that pull request tags the version and creates the GitHub release.

The release pull request is opened by a bot, so CI does not start on it by itself: close and reopen it to run the checks before merging.

## Versions before 1.0.0

Chutter stays on `0.0.x` until the [v0.1 milestone](https://github.com/Vervet-Labs/chutter/milestone/1) is done: `feat` and `fix` commits both bump the patch number.

The `v0.0.0` tag on the first commit is the starting point of these bumps. Do not delete it: without a previous release, release-please would propose `0.1.0` for a Python project.

To release a chosen version, such as `0.1.0` when its milestone is complete, add this footer to a commit merged to `main`:

```text
Release-As: 0.1.0
```

From then on, `feat` commits bump the minor number and `fix` commits the patch number, until `1.0.0`.
