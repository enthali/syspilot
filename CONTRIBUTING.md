# Contributing to Syspilot

Thank you for your interest in contributing to Syspilot.

## Accepted Contributions

Syspilot is developed using specification-driven **Change Contracts**. Contributions are accepted in three forms:

1. **GitHub Issue** — Report a bug, propose a feature, or describe a problem in [Issues](https://github.com/enthali/syspilot/issues).
2. **Change Contract proposal** — Propose a change following the [Change Process](docs/Syspilot%20Contracts/change.md) schema under [docs/changes/](docs/changes/).
3. **Complete vertical-slice Pull Request against `development`** — Target the `development` branch with a complete vertical slice containing:
   - Updated specification/Needs ([docs/syspilot/](docs/syspilot/))
   - Implementation or process artifacts
   - Automated tests
   - All checks passing locally (see below)

**Code-only feature pull requests without specification are not accepted.** If you are unsure about scope or specification placement, open an Issue or a Change Contract proposal first.

## Local Checks

Run these checks from the repository root before opening a pull request:

```bash
uv run python docs/docs-build.py clean
uv run python -m unittest discover -s tests
```

## Documentation & Architecture

For product architecture, specifications, and user guides, see [docs/](docs/).
To browse the rendered documentation locally, follow the
[build instructions](docs/operations.md#current-tooling).

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
