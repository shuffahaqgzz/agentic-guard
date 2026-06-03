# AgenticGuard AGENTS.md Doctor Implementation Audit

## Executive Verdict

Verdict: `pass-with-notes`

Reason: the current `agentic-guard` implementation is functionally ready for the visible AGENTS.md Doctor MVP behavior: it provides the expected Python package, CLI command, Markdown and JSON reports, heuristic scoring, expected exit codes, missing/weak/strong test coverage, example reports, and local verification passes. The note is that the exact original MVP goal prompt is not available in the visible session context, so exact Done-when wording from that prompt is `not-verifiable`; this report maps the auditable MVP requirements reconstructed from the current files and command output.

This is an implementation audit and heuristic readiness verification, not a formal security audit.

## Initial Count Report

| Item | Count or value | Evidence |
|---|---:|---|
| README main `##` sections | 10 | `rtk awk ... agentic-guard/README.md`, excluding fenced code blocks |
| Package name | `agentic-guard` | `agentic-guard/pyproject.toml` `[project].name` |
| CLI entrypoint | `agentic-guard = "agentic_guard.cli:main"` | `agentic-guard/pyproject.toml` `[project.scripts]` |
| Source Python files | 4 | `agentic-guard/src/agentic_guard/{__init__.py,__main__.py,agents_md.py,cli.py}` |
| Test cases | 8 | `agentic-guard/tests/test_agents_md_lint.py` has 8 `test_*` functions |
| Example reports | 2 | `agentic-guard/examples/weak-report.md`, `agentic-guard/examples/weak-report.json` |
| Original MVP Done-when items available in visible context | `not-verifiable` | The visible session context only includes the audit goal; exact original MVP prompt text is unavailable |
| Audit goal Done-when items | 8 | Current `/goal` prompt |

## Auditable MVP Requirement Mapping

Because the original MVP prompt text is unavailable in the visible context, the table below maps the AGENTS.md Doctor MVP behavior that can be audited from `README.md`, `pyproject.toml`, source, tests, examples, and command output. Exact parity with the original prompt wording remains `not-verifiable`.

| Requirement | Status | Evidence |
|---|---|---|
| Provide a package named `agentic-guard` | `met` | `agentic-guard/pyproject.toml` declares `[project].name = "agentic-guard"` |
| Provide CLI command `agentic-guard agents-md lint` | `met` | `agentic-guard/pyproject.toml` maps script to `agentic_guard.cli:main`; `agentic-guard/src/agentic_guard/cli.py` defines `agents-md` and `lint` subcommands |
| Default lint target is `./AGENTS.md` when no path is passed | `met` | `agentic-guard/src/agentic_guard/cli.py` sets lint `path` default to `AGENTS.md` |
| Default output format is Markdown | `met` | `agentic-guard/src/agentic_guard/cli.py` sets `--format` default to `markdown`; CLI verification returned a Markdown report |
| Support JSON output flag | `met` | `agentic-guard/src/agentic_guard/cli.py` supports `--format json`; CLI verification returned valid JSON |
| Calculate a heuristic readiness score and grade | `met` | `agentic-guard/src/agentic_guard/agents_md.py` computes weighted checks, clamps score to 0-100, and grades `strong`, `ready`, `partial`, or `weak` |
| Report missing or weak AGENTS.md instruction areas | `met` | `SECTION_CHECKS` covers repository structure, setup, tests, build/lint, coding rules, security, forbidden commands, dependency policy, and PR checklist; `WEAK_ACTIONABILITY` covers actionable details |
| Include passed checks in Markdown output | `met` | `render_markdown()` writes a `## Passed Checks` section; strong CLI verification shows 10 passed checks |
| Include a clear heuristic disclaimer and avoid formal security-audit claims | `met` | `DISCLAIMER` says heuristic readiness only and not a formal security audit; README repeats non-goal |
| Exit 0 for strong readiness | `met` | Markdown CLI verification on `strong_AGENTS.md` exited 0 with score 100 and grade `strong` |
| Exit 1 for existing files below readiness threshold | `met` | JSON CLI verification on `weak_AGENTS.md` exited 1 with score 0 and grade `weak` |
| Exit 2 for missing file or invalid usage | `met` | `agentic-guard/src/agentic_guard/cli.py` returns 2 when grade is `missing` or no handler is selected; missing-file behavior is covered by unittest |
| Cover at least missing, weak, and strong cases in tests | `met` | `agentic-guard/tests/test_agents_md_lint.py` includes tests for missing temp path, weak fixture, and strong fixture |
| Provide example Markdown and JSON reports | `met` | `agentic-guard/examples/weak-report.md` and `agentic-guard/examples/weak-report.json` exist |
| Avoid runtime dependencies outside the standard library | `met` | `agentic-guard/pyproject.toml` has `dependencies = []`; imports are standard library only |
| Exact Done-when mapping against original MVP prompt text | `not-verifiable` | The exact original MVP prompt is not present in the visible session context |

## CLI Behavior Audit

### Markdown default

Command:

```bash
rtk env PYTHONPATH=agentic-guard/src python -m agentic_guard agents-md lint agentic-guard/tests/fixtures/strong_AGENTS.md
```

Exit code: `0`

Summary:

- Output started with `# AGENTS.md Doctor Report`.
- Path was `agentic-guard/tests/fixtures/strong_AGENTS.md`.
- Heuristic readiness score was `100/100`.
- Grade was `strong`.
- High severity findings were `0`.
- Findings section said no findings.
- Passed checks included repository structure, setup commands, test commands, build or lint commands, coding rules, security rules, forbidden commands, dependency policy, PR checklist, and actionable details.

Status: `met`

### JSON flag

Command:

```bash
rtk env PYTHONPATH=agentic-guard/src python -m agentic_guard agents-md lint agentic-guard/tests/fixtures/weak_AGENTS.md --format json
```

Exit code: `1`

Summary:

- Output was JSON.
- Path was `agentic-guard/tests/fixtures/weak_AGENTS.md`.
- Score was `0`.
- Grade was `weak`.
- `summary.high_findings` was `4`.
- `summary.total_findings` was `10`.
- Findings included missing repository structure, setup commands, test commands, build/lint commands, coding rules, security rules, forbidden commands, dependency policy, PR checklist, and weak actionability.

Status: `met`

## Packaging Audit

| Packaging item | Status | Evidence |
|---|---|---|
| Package name | `met` | `agentic-guard/pyproject.toml`: `name = "agentic-guard"` |
| Python requirement | `met` | `agentic-guard/pyproject.toml`: `requires-python = ">=3.10"` |
| Dependency list | `met` | `agentic-guard/pyproject.toml`: `dependencies = []` |
| CLI script entrypoint | `met` | `agentic-guard/pyproject.toml`: `agentic-guard = "agentic_guard.cli:main"` |
| Build backend | `met` | `setuptools.build_meta` with `setuptools>=68` |

No dependency was added or changed during this audit.

## Tests Audit

Required command:

```bash
rtk python -m unittest discover -s agentic-guard/tests -p 'test_*.py'
```

Exit code: `0`

Summary:

```text
Ran 8 tests in 0.005s
OK
```

Case coverage:

| Case | Status | Evidence |
|---|---|---|
| Missing AGENTS.md | `met` | `test_missing_agents_md_reports_missing_file` verifies score `0`, grade `missing`, `AGENTS_MD_MISSING`, and high severity |
| Weak AGENTS.md | `met` | `test_weak_agents_md_gets_low_score_and_missing_section_findings` verifies score below 50 and key missing findings |
| Strong AGENTS.md | `met` | `test_strong_agents_md_gets_high_score_and_no_high_findings` verifies score at least 85, grade `strong`, and no high findings |
| Markdown renderer | `met` | `test_markdown_report_labels_score_as_heuristic_readiness` verifies heuristic score label, disclaimer, and findings heading |
| Passed checks naming | `met` | `test_passed_checks_use_positive_names` verifies strong report uses positive `HAS_*` names |
| CLI JSON | `met` | `test_cli_outputs_json_for_agents_md_lint` verifies exit 1 and JSON payload fields |
| CLI Markdown default | `met` | `test_cli_defaults_to_markdown_for_agents_md_lint` verifies exit 0 and Markdown report heading |
| JSON renderer validity | `met` | `test_json_renderer_returns_valid_pretty_json` verifies valid JSON and strong grade |

## Compile Audit

Required command:

```bash
rtk python -m compileall agentic-guard
```

Exit code: `0`

Summary:

- Compileall listed `agentic-guard`, `examples`, `src`, `src/agentic_guard`, `tests`, and `tests/fixtures`.
- No compile errors were reported.

Status: `met`

## Limitations And Risks

- Exact original MVP Done-when wording is unavailable in the visible session context, so exact requirement-to-evidence parity is `not-verifiable`.
- The analyzer is keyword and structure heuristic based. It can miss high-quality instructions that use unexpected wording and can reward shallow text containing expected keywords.
- The readiness score does not inspect source code, dependency vulnerabilities, secrets, CI, runtime configuration, or repository history.
- CLI verification used `PYTHONPATH=agentic-guard/src` instead of installing the package, to avoid changing dependencies or environment state.
- `rtk python` currently resolves through `/home/infra/.local/bin/python`, which is a symlink to `/home/linuxbrew/.linuxbrew/bin/python3` and ultimately Python `3.14.4`. In this environment, that symlink is required for the observed `rtk python` command path. The package requirement is `>=3.10`, so the observed interpreter satisfies the requirement.
- A direct `rtk test -L /home/infra/.local/bin/python` probe failed because this shell path interpreted `-L` as an illegal option. The symlink status was verified instead with `rtk ls -l /home/infra/.local/bin/python` and `rtk python -c "..."`.

## Final Audit Result

The implementation is ready for the visible AGENTS.md Doctor MVP behavior with notes about unavailable original prompt text. Recommended next slice: recover or attach the original MVP goal prompt, then re-run this audit with exact Done-when wording and update only the requirement mapping section if the recovered prompt differs from the reconstructed requirements above.
