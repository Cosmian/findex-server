# Contributing

Below are the conventions that are used in the repository and that should be respected when working on the repository. Please respect them if you are are submitting code, and try to make sure of their enforcement if you a reviewer.

## Code Style and Linting

### Clippy Directives

- All `#[allow(clippy::...)]` directives must be accompanied by an explanatory comment justifying the bypass. Example:

  ```rust
  #[allow(clippy::cognitive_complexity)] // Allowing this because the cognitive complexity cannot be reduced further
  fn complex_domain_logic() {
      // ...
  }
  ```

## Pull Request Process

This projects follow the [git-flow branching model](https://git-flow.readthedocs.io/fr/latest/presentation.html).
To contribute a new feature, pull the `develop` branch locally and submit a PR to be merged into `develop` then request review from at least one team member.

## Releasing

Releases are driven by the **Release (Git-flow)** workflow (`.github/workflows/release.yml`),
started manually from the Actions tab on the `develop` branch:

1. Run the workflow with `old-version` (current workspace version) and `version` (the release version).
   It creates `release/<version>`, bumps the versions (`Cargo.toml`, crate manifests, `Cargo.lock`,
   `Dockerfile`, `documentation/docs/quick_start.md`) with `.github/scripts/release/`, and writes the
   `CHANGELOG.md` entry with git-cliff, configured by `cliff.toml`.
2. The `main.yml` CI must pass on the release branch.
3. The workflow merges the release into `main`, tags it (without `v` prefix), merges it back into
   `develop`; the tag triggers the publication pipeline (`main_release.yml`).

If the validation fails, fix the cause (push a fix commit to `release/<version>` if needed) and rerun
the workflow with the same inputs: the existing release branch is resumed.
Set `old-version` equal to `version` when `develop` already carries the release version and changelog entry.

The workflow uses the `PAT_TOKEN` organization secret, whose owner must be able to push to the protected
`main` and `develop` branches. The release script tests run with `python3 -m unittest tests/release_test.py`.

## License

By contributing to this project, you agree that your contributions will be licensed under the project's license.
