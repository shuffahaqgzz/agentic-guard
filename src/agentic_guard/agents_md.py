from __future__ import annotations

from dataclasses import asdict, dataclass
import json
import re
from pathlib import Path
from typing import Iterable


DISCLAIMER = (
    "Heuristic readiness score only. This is not a formal security audit "
    "and does not prove that a repository is safe."
)


@dataclass(frozen=True)
class Finding:
    code: str
    severity: str
    title: str
    message: str
    recommendation: str


@dataclass(frozen=True)
class SectionCheck:
    code: str
    title: str
    weight: int
    severity: str
    keywords: tuple[str, ...]
    message: str
    recommendation: str


@dataclass(frozen=True)
class Report:
    path: str
    score: int
    grade: str
    findings: list[Finding]
    passed_checks: list[str]
    summary: dict[str, str | int]


SECTION_CHECKS: tuple[SectionCheck, ...] = (
    SectionCheck(
        code="MISSING_REPOSITORY_STRUCTURE",
        title="Repository structure guidance is missing",
        weight=10,
        severity="medium",
        keywords=("repository structure", "project structure", "important paths", "src/", "tests/"),
        message="The file does not clearly describe important repository paths.",
        recommendation="Add a repository structure section listing key directories and their purpose.",
    ),
    SectionCheck(
        code="MISSING_SETUP_COMMANDS",
        title="Setup commands are missing",
        weight=12,
        severity="high",
        keywords=("setup", "install", "quick start", "python -m venv", "pip install", "npm install", "pnpm install"),
        message="The file does not give agents a concrete setup path.",
        recommendation="Add setup commands that can be copied directly.",
    ),
    SectionCheck(
        code="MISSING_TEST_COMMANDS",
        title="Test commands are missing",
        weight=12,
        severity="high",
        keywords=("test", "unittest", "pytest", "npm test", "go test", "cargo test"),
        message="The file does not identify how agents should verify behavior.",
        recommendation="Add the focused and full test commands expected before completion.",
    ),
    SectionCheck(
        code="MISSING_BUILD_OR_LINT_COMMANDS",
        title="Build or lint commands are missing",
        weight=8,
        severity="medium",
        keywords=("lint", "build", "typecheck", "compileall", "ruff", "mypy", "npm run build"),
        message="The file does not include build, lint, typecheck, or compile commands.",
        recommendation="Add the relevant build/lint/typecheck command for this repository.",
    ),
    SectionCheck(
        code="MISSING_CODING_RULES",
        title="Coding rules are missing",
        weight=10,
        severity="medium",
        keywords=("coding rules", "code style", "conventions", "style", "patterns", "module boundaries"),
        message="The file does not explain local coding conventions.",
        recommendation="Add concise coding rules that tell agents how to preserve existing style.",
    ),
    SectionCheck(
        code="MISSING_SECURITY_RULES",
        title="Security rules are missing",
        weight=16,
        severity="high",
        keywords=("security", "secret", "token", "password", "private key", "redact", "auth"),
        message="The file does not give agents security constraints.",
        recommendation="Add rules for secrets, credentials, sensitive logs, auth, and permission boundaries.",
    ),
    SectionCheck(
        code="MISSING_FORBIDDEN_COMMANDS",
        title="Forbidden or approval-required commands are missing",
        weight=14,
        severity="high",
        keywords=("forbidden", "approval", "destructive", "rm -rf", "git reset --hard", "delete", "drop database"),
        message="The file does not list destructive commands that require explicit approval.",
        recommendation="Add a forbidden commands section with examples such as destructive filesystem, Git, database, and production commands.",
    ),
    SectionCheck(
        code="MISSING_DEPENDENCY_POLICY",
        title="Dependency install policy is missing",
        weight=10,
        severity="medium",
        keywords=("dependency", "dependencies", "package manager", "lockfile", "pip install", "npm install", "cargo add"),
        message="The file does not define when agents may install or add dependencies.",
        recommendation="Add a dependency policy covering package manager choice, lockfiles, and approval expectations.",
    ),
    SectionCheck(
        code="MISSING_PR_CHECKLIST",
        title="Pull request checklist is missing",
        weight=10,
        severity="medium",
        keywords=("pull request", "pr checklist", "review checklist", "tests passed", "validation", "rollback"),
        message="The file does not describe expected final evidence for a PR or change summary.",
        recommendation="Add a PR checklist with validation evidence, risk notes, and rollback guidance.",
    ),
)


def analyze_agents_md(path: str | Path) -> Report:
    target = Path(path)
    normalized_path = str(target)

    if not target.exists():
        finding = Finding(
            code="AGENTS_MD_MISSING",
            severity="high",
            title="AGENTS.md file is missing",
            message="No AGENTS.md file was found at the requested path.",
            recommendation="Create an AGENTS.md file with setup, test, security, dependency, and review instructions.",
        )
        return Report(
            path=normalized_path,
            score=0,
            grade="missing",
            findings=[finding],
            passed_checks=[],
            summary={
                "total_findings": 1,
                "high_findings": 1,
                "disclaimer": DISCLAIMER,
            },
        )

    content = target.read_text(encoding="utf-8")
    lowered = _normalize(content)
    findings: list[Finding] = []
    passed_checks: list[str] = []
    score = 0

    for check in SECTION_CHECKS:
        if _has_any_keyword(lowered, check.keywords):
            score += check.weight
            passed_checks.append(_passed_code(check.code))
        else:
            findings.append(
                Finding(
                    code=check.code,
                    severity=check.severity,
                    title=check.title,
                    message=check.message,
                    recommendation=check.recommendation,
                )
            )

    if _has_actionable_details(content):
        score += 6
        passed_checks.append("ACTIONABLE_DETAILS")
    else:
        findings.append(
            Finding(
                code="WEAK_ACTIONABILITY",
                severity="medium",
                title="Instructions are not actionable enough",
                message="The file is short or lacks concrete commands/checklists that agents can follow.",
                recommendation="Add copyable commands, clear bullets, and explicit validation expectations.",
            )
        )

    score = max(0, min(100, score))
    high_count = sum(1 for finding in findings if finding.severity == "high")

    return Report(
        path=normalized_path,
        score=score,
        grade=_grade(score),
        findings=findings,
        passed_checks=passed_checks,
        summary={
            "total_findings": len(findings),
            "high_findings": high_count,
            "disclaimer": DISCLAIMER,
        },
    )


def render_markdown(report: Report) -> str:
    lines = [
        "# AGENTS.md Doctor Report",
        "",
        f"- Path: `{report.path}`",
        f"- Heuristic Readiness Score: {report.score}/100",
        f"- Grade: `{report.grade}`",
        f"- High Severity Findings: {report.summary['high_findings']}",
        f"- Disclaimer: {DISCLAIMER}",
        "",
        "## Findings",
        "",
    ]

    if not report.findings:
        lines.append("No findings. Keep this file updated as repository workflows change.")
    else:
        for finding in report.findings:
            lines.extend(
                [
                    f"### {finding.code}",
                    "",
                    f"- Severity: `{finding.severity}`",
                    f"- Title: {finding.title}",
                    f"- Finding: {finding.message}",
                    f"- Recommendation: {finding.recommendation}",
                    "",
                ]
            )

    lines.extend(
        [
            "",
            "## Passed Checks",
            "",
        ]
    )

    if report.passed_checks:
        lines.extend(f"- {code}" for code in report.passed_checks)
    else:
        lines.append("No checks passed.")

    return "\n".join(lines).rstrip() + "\n"


def render_json(report: Report) -> str:
    return json.dumps(asdict(report), indent=2, sort_keys=True) + "\n"


def _normalize(content: str) -> str:
    lowered = content.lower()
    return re.sub(r"\s+", " ", lowered)


def _has_any_keyword(content: str, keywords: Iterable[str]) -> bool:
    return any(keyword.lower() in content for keyword in keywords)


def _has_actionable_details(content: str) -> bool:
    bullet_count = len(re.findall(r"(?m)^\s*[-*]\s+", content))
    has_code_block = "```" in content
    return len(content.strip()) >= 500 and bullet_count >= 5 and has_code_block


def _passed_code(missing_code: str) -> str:
    if missing_code.startswith("MISSING_"):
        return "HAS_" + missing_code.removeprefix("MISSING_")
    return "HAS_" + missing_code


def _grade(score: int) -> str:
    if score >= 85:
        return "strong"
    if score >= 70:
        return "ready"
    if score >= 50:
        return "partial"
    return "weak"
