# AGENTS.md Doctor Plan Implementation Audit

## Executive Verdict

- Verdict: `pass-with-notes`
- Reason: The `agentic-guard` implementation covers the MVP command, heuristic scoring, Markdown/JSON output, recommendations, package metadata, and local tests. Notes remain because section weakness detection is mostly missing-section plus global actionability heuristic, not section-specific weak guidance detection, and the Markdown example differs from live renderer output by one blank line.
- Audit type: implementation audit and heuristic/readiness verification only. This is not a formal security audit.

## Scope And Evidence Sources

- Plan: `AGENTS_MD_DOCTOR_EXECUTION_PLAN.md`
- Implementation root: `agentic-guard/`
- Main source files: `agentic-guard/src/agentic_guard/agents_md.py`, `agentic-guard/src/agentic_guard/cli.py`
- Tests: `agentic-guard/tests/test_agents_md_lint.py`
- Fixtures: `agentic-guard/tests/fixtures/weak_AGENTS.md`, `agentic-guard/tests/fixtures/strong_AGENTS.md`
- Examples: `agentic-guard/examples/weak-report.md`, `agentic-guard/examples/weak-report.json`
- Packaging: `agentic-guard/pyproject.toml`

## First-Pass Counts

| Artifact | Result |
|---|---:|
| `AGENTS_MD_DOCTOR_EXECUTION_PLAN.md` MVP Scope items | 5 |
| `AGENTS_MD_DOCTOR_EXECUTION_PLAN.md` Non-goals items | 3 |
| `AGENTS_MD_DOCTOR_EXECUTION_PLAN.md` Work Breakdown slices | 5 |
| `AGENTS_MD_DOCTOR_EXECUTION_PLAN.md` Immediate Next Actions | 3 |
| `agentic-guard/README.md` main `##` sections outside fenced code | 10 |
| `agentic-guard/pyproject.toml` package name | `agentic-guard` |
| `agentic-guard/pyproject.toml` Python requirement | `>=3.10` |
| `agentic-guard/pyproject.toml` dependency count | 0 |
| `agentic-guard/pyproject.toml` CLI script entrypoint | `agentic_guard.cli:main` |
| `agentic-guard/src/agentic_guard/` Python source files | 4 |
| `agentic-guard/tests/test_agents_md_lint.py` `test_*` count | 8 |
| `agentic-guard/examples/` example report files | 2 |

## MVP Scope Mapping

| Plan bullet | Status | Evidence |
|---|---|---|
| Baca root `AGENTS.md`. | `met` | `agentic-guard/src/agentic_guard/cli.py` defines the lint path argument with `default="AGENTS.md"`. `agentic-guard/src/agentic_guard/agents_md.py` reads the requested path with `Path(path)` and `read_text(encoding="utf-8")` when it exists. |
| Deteksi section hilang atau lemah. | `partial` | Missing-section checks are implemented through `SECTION_CHECKS` in `agentic-guard/src/agentic_guard/agents_md.py`, producing finding codes such as `MISSING_TEST_COMMANDS` and `MISSING_SECURITY_RULES`. Weakness detection exists as `WEAK_ACTIONABILITY`, based on length, bullet count, and fenced code blocks. This is not section-specific weak guidance detection, so the implementation only partially covers "hilang atau lemah." |
| Beri readiness score konservatif. | `met` | `agentic-guard/src/agentic_guard/agents_md.py` uses weighted checks, clamps score to 0-100, grades below 85 as non-strong, and includes the disclaimer "Heuristic readiness score only." CLI verification on `weak_AGENTS.md` returned score 0 and exit 1; `strong_AGENTS.md` returned score 100 and exit 0. |
| Output Markdown dan JSON. | `met` | `render_markdown()` and `render_json()` exist in `agentic-guard/src/agentic_guard/agents_md.py`. `agentic-guard/src/agentic_guard/cli.py` exposes `--format` choices `markdown` and `json`, defaulting to `markdown`. CLI verification produced both Markdown and valid JSON output. |
| Beri rekomendasi section yang perlu ditambah. | `met` | Each `SectionCheck` in `agentic-guard/src/agentic_guard/agents_md.py` includes a `recommendation`. Markdown and JSON reports include these recommendations for missing areas. |

## Non-Goals Mapping

| Plan bullet | Status | Evidence |
|---|---|---|
| Tidak membuat VS Code extension di MVP. | `met` | Scoped files under `agentic-guard/` contain a Python package, README, examples, docs, and tests. No VS Code extension manifest or extension source was observed in scoped files. |
| Tidak auto-fix file user secara default. | `met` | `agentic-guard/src/agentic_guard/cli.py` exposes only `agents-md lint` with path and `--format`. `agentic-guard/src/agentic_guard/agents_md.py` reads files and renders reports; no write-back or fix flag is implemented. README also states "It does not auto-fix `AGENTS.md`." |
| Tidak mengklaim score sebagai audit keamanan formal. | `met` | `DISCLAIMER` in `agentic-guard/src/agentic_guard/agents_md.py` says it is not a formal security audit. README purpose, sample outputs, and limitations repeat that constraint. |

Unsupported-claim check: within scoped files, no claim was found that this is a formal security audit, no public adoption/star/package-availability claim was used, and no auto-fix behavior was exposed.

## Immediate Next Actions Mapping

| Plan item | Status | Evidence |
|---|---|---|
| Finalize section rubric. | `met` | `SECTION_CHECKS` in `agentic-guard/src/agentic_guard/agents_md.py` defines 9 weighted checks covering repository structure, setup, tests, build/lint, coding rules, security, forbidden commands, dependency policy, and PR checklist. README documents the same rubric areas. |
| Draft report examples. | `partial` | `agentic-guard/examples/weak-report.md` and `agentic-guard/examples/weak-report.json` exist. JSON example is byte-for-byte synchronized with live renderer output. Markdown example differs from live renderer output by one extra blank line before `## Passed Checks`, so it is usable but not fully synchronized. |
| Decide command name: `agentic-guard agents-md lint` as recommended. | `met` | README documents `agentic-guard agents-md lint`. `agentic-guard/src/agentic_guard/cli.py` implements `agents-md` and `lint` subcommands. `agentic-guard/pyproject.toml` exposes the `agentic-guard` script entrypoint. |

## Work Breakdown Readiness

| Slice | Status | Evidence |
|---:|---|---|
| 1 Rubric minimum | `met` | `SECTION_CHECKS` defines codes, severity, weights, keywords, messages, and recommendations. |
| 2 Finding model | `met` | `Finding`, `SectionCheck`, and `Report` dataclasses in `agentic-guard/src/agentic_guard/agents_md.py` provide stable fields. |
| 3 Report example | `partial` | Markdown and JSON examples exist. JSON sync diff returned exit 0; Markdown diff returned exit 1 due only to one blank line before `## Passed Checks`. |
| 4 Fixture plan | `partial` | `weak_AGENTS.md` and `strong_AGENTS.md` fixtures exist. A missing case is covered via temporary path in tests. No overlong fixture was observed. |
| 5 CI usage plan | `not-verifiable` | README includes development commands, but no GitHub Actions example concept was observed in scoped files. The plan only required not claiming workflow pass; no unsupported workflow-pass claim was observed. |

## CLI Behavior Audit

| Command | Exit code | Output summary |
|---|---:|---|
| `rtk env PYTHONPATH=agentic-guard/src python -m agentic_guard agents-md lint agentic-guard/tests/fixtures/strong_AGENTS.md` | 0 | Markdown output by default. Report title `# AGENTS.md Doctor Report`, score `100/100`, grade `strong`, no findings, passed checks listed. |
| `rtk env PYTHONPATH=agentic-guard/src python -m agentic_guard agents-md lint agentic-guard/tests/fixtures/weak_AGENTS.md` | 1 | Markdown output by default. Report score `0/100`, grade `weak`, 4 high severity findings, 10 total findings, recommendations included. |
| `rtk env PYTHONPATH=agentic-guard/src python -m agentic_guard agents-md lint agentic-guard/tests/fixtures/weak_AGENTS.md --format json` | 1 | JSON output with `grade: weak`, `score: 0`, `summary.high_findings: 4`, `summary.total_findings: 10`, and findings array. JSON parsed successfully in tests. |

CLI behavior matches README exit code documentation: `0` for strong score, `1` for existing file below threshold, and source code returns `2` for missing file or invalid top-level usage.

## Packaging Audit

| Field | Evidence |
|---|---|
| Package name | `agentic-guard` from `agentic-guard/pyproject.toml` `[project].name` |
| Python requirement | `>=3.10` from `[project].requires-python` |
| Dependencies | Empty list `[]`; dependency count 0 |
| Build backend | `setuptools.build_meta` |
| Build requirements | `setuptools>=68` |
| CLI script entrypoint | `agentic-guard = "agentic_guard.cli:main"` |
| Package discovery | `tool.setuptools.packages.find.where = ["src"]` |

No new dependency or Python requirement change is needed for this audit.

## Tests Audit

| Test area | Status | Evidence |
|---|---|---|
| Missing `AGENTS.md` case | `met` | `test_missing_agents_md_reports_missing_file` creates a missing temporary `AGENTS.md` path and verifies score 0, grade `missing`, finding code `AGENTS_MD_MISSING`, severity `high`. |
| Weak `AGENTS.md` case | `met` | `test_weak_agents_md_gets_low_score_and_missing_section_findings` uses `tests/fixtures/weak_AGENTS.md` and checks low score plus missing test/security/dependency/actionability findings. |
| Strong `AGENTS.md` case | `met` | `test_strong_agents_md_gets_high_score_and_no_high_findings` uses `tests/fixtures/strong_AGENTS.md` and checks score >=85, grade `strong`, and no high findings. |
| Markdown renderer | `met` | `test_markdown_report_labels_score_as_heuristic_readiness` verifies heuristic label, non-formal-security disclaimer, and findings section. |
| Positive passed checks | `met` | `test_passed_checks_use_positive_names` verifies `HAS_TEST_COMMANDS` and avoids `MISSING_TEST_COMMANDS` in passed checks. |
| CLI JSON | `met` | `test_cli_outputs_json_for_agents_md_lint` verifies exit code 1 for weak fixture and parses JSON output. |
| CLI Markdown default | `met` | `test_cli_defaults_to_markdown_for_agents_md_lint` verifies exit code 0 for strong fixture and Markdown report title with no `--format` flag. |
| JSON renderer | `met` | `test_json_renderer_returns_valid_pretty_json` parses rendered JSON and checks grade plus findings type. |

Verification command:

```bash
rtk python -m unittest discover -s agentic-guard/tests -p 'test_*.py'
```

Result: exit code 0; summary `Ran 8 tests in 0.004s`, `OK`.

## Compile Verification

Command:

```bash
rtk python -m compileall agentic-guard
```

Result: exit code 0; summary listed `agentic-guard`, `docs`, `examples`, `src`, `src/agentic_guard`, `tests`, and `tests/fixtures`.

## Example Synchronization Checks

| Command | Exit code | Result |
|---|---:|---|
| `rtk bash -lc 'diff -u agentic-guard/examples/weak-report.md <(PYTHONPATH=agentic-guard/src python - <<"...")'` | 1 | Markdown example differs from live renderer output by one added blank line before `## Passed Checks`. |
| `rtk bash -lc 'diff -u agentic-guard/examples/weak-report.json <(PYTHONPATH=agentic-guard/src python - <<"...")'` | 0 | JSON example is synchronized with live renderer output. |

## Notes And Risks

- The analyzer is intentionally heuristic. It can identify missing keyword areas and weak global actionability, but it does not deeply assess whether a present section is truly useful.
- No auto-fix behavior was found.
- No formal security audit claim was found.
- `rtk git status --short` could not be used for diff evidence because `/home/infra/projects/vibe-coding-plan` is not a Git repository.
- `compileall` may create or refresh Python bytecode cache files as a normal side effect of the requested verification command.

## Recommended Next Slice

Tighten the "weak section" part of the rubric: add section-specific weakness checks for shallow sections that contain expected keywords but lack concrete commands, forbidden examples, validation steps, or dependency policy details. As a small cleanup, regenerate or adjust `agentic-guard/examples/weak-report.md` so it is byte-for-byte synchronized with `render_markdown()`.
