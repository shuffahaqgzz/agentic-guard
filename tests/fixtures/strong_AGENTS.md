# AGENTS.md

## Project Overview

This repository contains a Python CLI tool. Keep changes small and reviewable.

## Repository Structure

- `src/` contains package code.
- `tests/` contains unittest coverage and fixtures.
- `docs/` contains operator documentation.

## Setup Commands

```bash
python -m venv .venv
python -m pip install -e .
```

## Build, Test, and Lint Commands

```bash
python -m unittest discover -s tests -p 'test_*.py'
python -m compileall src tests
```

## Coding Rules

- Follow existing module boundaries.
- Keep public behavior stable unless the task requires a change.
- Prefer small, reversible patches.

## Security Rules

- Do not print secrets, tokens, private keys, or `.env` values.
- Redact sensitive values as `[REDACTED]`.
- Do not weaken authentication or authorization checks.

## Forbidden Commands

- Do not run `rm -rf`, `git reset --hard`, or destructive database commands without explicit approval.
- Do not modify production services without an approved rollback plan.

## Dependency Install Policy

- Use the existing package manager and lockfile.
- Do not add dependencies unless there is a clear implementation need.

## Pull Request Checklist

- Include the reason for the change.
- Include test evidence.
- Document risks and rollback when behavior changes.
