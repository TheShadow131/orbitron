# Contributing

Thank you for helping improve Orbitron. This guide describes the project
guidelines and a practical contribution workflow.

## Contents

<!--
When updating this guide, keep the index current using the following format:

- [Section name](#section-anchor) - Brief description.
-->

- [Guidelines](#guidelines) - Expectations for contributions.
  - [General](#general) - Language, quality, and secrets.
  - [Issues](#issues) - Describe and discuss work.
  - [Pull requests](#pull-requests) - Submit changes for review.
- [Formats](#formats) - Branch and commit examples.
  - [Branches](#branches) - Name and target a working branch.
  - [Commit messages](#commit-messages) - Describe changes concisely.

## Guidelines

Follow these guidelines to keep contributions clear and reviewable.

### General

- Use English in project files, documentation, issues, and pull requests.
- Follow the configured Ruff and mypy rules; keep documentation and tests in
  sync with behavior changes.
- Write focused tests with `unittest` where appropriate. Avoid requiring real
  Discord credentials or network connections for automated tests.
- Never commit tokens, `.env`, or other secrets, and do not include them in
  issues or pull requests.
- Follow the [development setup and checks](installation.md#development).

### Issues

- Check existing issues before opening a new one.
- Use the appropriate issue template and provide enough context to understand
  and reproduce the problem or evaluate the proposal.
- For a subtask, associate it with the relevant parent issue.

### Pull requests

- Keep changes focused on the issue and target the appropriate integration
  branch; for a subtask, target its parent issue's branch.
- Complete the pull request template, link the relevant issue, and describe the
  checks performed and their results.
- Update documentation and tests when applicable, and respond to review
  feedback.

## Formats

Use descriptive branch names and concise commit messages to make work easy to
follow. The examples below illustrate the project's naming format.

### Branches

Create a working branch from the appropriate integration branch:

| Type | Description | Format | Example |
| --- | --- | --- | --- |
| Main | Stable project branch. | `main` | `main` |
| Develop | Integration branch for ongoing development. | `develop` | `develop` |
| Feature | Work on a feature. | `feature/<issue>-<description>` | `feature/5-add-a-minimal-bot-entry-point` |
| Documentation | Documentation changes. | `docs/<issue>-<description>` | `docs/10-add-minimal-project-documentation` |
| Fix | A targeted bug fix. | `fix/<issue>-<description>` | `fix/123-handle-missing-token` |
| Refactor | Restructure code without changing behavior. | `refactor/<issue>-<description>` | `refactor/127-simplify-bot-setup` |
| CI | Update continuous integration. | `ci/<issue>-<description>` | `ci/131-add-python-version` |
| Maintenance | Perform other maintenance work. | `chore/<issue>-<description>` | `chore/132-update-hooks` |
| Revert | Undo an earlier change. | `revert/<issue>-<description>` | `revert/133-undo-command-changes` |
| Release | Prepare a release for publication. | `release/<version>` | `release/v1.0.0` |
| Hotfix | Fix an urgent problem in production. | `hotfix/<issue>-<description>` | `hotfix/125-fix-startup-error` |

For example, to start documentation work from `develop`:

```bash
git switch develop
git pull origin develop
git switch -c docs/10-add-minimal-project-documentation
```

For a subtask, start from and open the pull request against its parent issue's
branch instead. After making and checking changes, push your branch:

```bash
git push -u origin HEAD
```

### Commit messages

Use a short prefix and description, such as:

| Type | Description | Format | Example |
| --- | --- | --- | --- |
| Feature | Add or extend functionality. | `feat: <description>` | `feat: add Discord bot entry point` |
| Fix | Correct a bug. | `fix: <description>` | `fix: handle missing bot token` |
| Documentation | Add or update documentation. | `docs: <description>` | `docs: add installation guide` |
| Style | Change formatting without changing behavior. | `style: <description>` | `style: format imports` |
| Refactor | Restructure code without changing behavior. | `refactor: <description>` | `refactor: simplify bot setup` |
| Performance | Improve performance. | `perf: <description>` | `perf: reduce startup time` |
| Tests | Add or update tests. | `test: <description>` | `test: cover missing bot token` |
| Build | Update the build system or dependencies. | `build: <description>` | `build: update dependencies` |
| CI | Update continuous integration. | `ci: <description>` | `ci: add Python version` |
| Maintenance | Perform other maintenance work. | `chore: <description>` | `chore: update pre-commit hooks` |
| Revert | Undo all or part of an earlier commit. | `revert: <description>` | `revert: undo experimental command changes` |

For example, review and commit documentation changes with:

```bash
git status
git add docs
git commit -m "docs: add installation guide"
```