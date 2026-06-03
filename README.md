# AgenticGuard

AgenticGuard is a small CLI toolkit for heuristic repository-readiness guardrails for AI coding agents.

The MVP ships one module:

```bash
agentic-guard agents-md lint
```

## Purpose

This command reads an `AGENTS.md` file, calculates a conservative heuristic readiness score, and reports missing or weak instruction areas. It is intended to help maintainers make agent instructions more actionable before they let AI coding agents work in a repository.

AgenticGuard does not perform a formal security audit.

## Requirements

- Python 3.10 or newer
- No runtime dependency outside the Python standard library
- Local filesystem access to the target `AGENTS.md`

## Install

From this directory:

```bash
python3 -m pip install -e .
```

After install, the CLI entrypoint is:

```bash
agentic-guard --help
```

For development without installing:

```bash
PYTHONPATH=src python3 -m agentic_guard --help
```

## CLI Usage

Lint the default `./AGENTS.md`:

```bash
agentic-guard agents-md lint
```

Lint a specific file:

```bash
agentic-guard agents-md lint path/to/AGENTS.md
```

Return JSON instead of Markdown:

```bash
agentic-guard agents-md lint path/to/AGENTS.md --format json
```

Exit codes:

- `0`: strong readiness score, currently 85 or higher
- `1`: file exists but readiness score is below 85
- `2`: `AGENTS.md` is missing or CLI usage is invalid

## What It Checks

The MVP rubric looks for these instruction areas:

- Repository structure
- Setup commands
- Test commands
- Build, lint, or typecheck commands
- Coding rules
- Security rules
- Forbidden or approval-required commands
- Dependency install policy
- Pull request or review checklist
- Actionable details such as bullets and copyable command blocks

The score is intentionally conservative. A high score means the file appears useful for agent readiness. It does not prove the repository is secure.

## Sample Markdown Output

```markdown
# AGENTS.md Doctor Report

- Path: `agentic-guard/tests/fixtures/weak_AGENTS.md`
- Heuristic Readiness Score: 0/100
- Grade: `weak`
- High Severity Findings: 4
- Disclaimer: Heuristic readiness score only. This is not a formal security audit and does not prove that a repository is safe.

## Findings

### MISSING_SETUP_COMMANDS

- Severity: `high`
- Title: Setup commands are missing
- Finding: The file does not give agents a concrete setup path.
- Recommendation: Add setup commands that can be copied directly.

## Passed Checks

No checks passed.
```

See [examples/weak-report.md](examples/weak-report.md) for a fuller example.

## Sample JSON Output

```json
{
  "grade": "weak",
  "path": "agentic-guard/tests/fixtures/weak_AGENTS.md",
  "score": 0,
  "summary": {
    "disclaimer": "Heuristic readiness score only. This is not a formal security audit and does not prove that a repository is safe.",
    "high_findings": 4,
    "total_findings": 10
  }
}
```

See [examples/weak-report.json](examples/weak-report.json) for a fuller example.

## Development

Run tests:

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```

Run compile check from the repository root:

```bash
python3 -m compileall agentic-guard
```

Run the CLI locally from this directory without installing:

```bash
PYTHONPATH=src python3 -m agentic_guard agents-md lint tests/fixtures/strong_AGENTS.md
```

## Limitations

- The analyzer uses keyword and structure heuristics.
- It can miss good guidance that uses uncommon wording.
- It can reward weak guidance that happens to include expected keywords.
- It does not parse project-specific build systems.
- It does not inspect source code, dependencies, secrets, GitHub Actions, or runtime configuration.
- It does not auto-fix `AGENTS.md`.

## Non-goals

- No formal security audit claim.
- No secrets scanner in this MVP.
- No dependency vulnerability scanner in this MVP.
- No GitHub Action in this MVP.
- No automatic rewrite or generation of `AGENTS.md`.
- No network access required for CLI execution.
