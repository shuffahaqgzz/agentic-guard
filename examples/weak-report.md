# AGENTS.md Doctor Report

- Path: `agentic-guard/tests/fixtures/weak_AGENTS.md`
- Heuristic Readiness Score: 0/100
- Grade: `weak`
- High Severity Findings: 4
- Disclaimer: Heuristic readiness score only. This is not a formal security audit and does not prove that a repository is safe.

## Findings

### MISSING_REPOSITORY_STRUCTURE

- Severity: `medium`
- Title: Repository structure guidance is missing
- Finding: The file does not clearly describe important repository paths.
- Recommendation: Add a repository structure section listing key directories and their purpose.

### MISSING_SETUP_COMMANDS

- Severity: `high`
- Title: Setup commands are missing
- Finding: The file does not give agents a concrete setup path.
- Recommendation: Add setup commands that can be copied directly.

### MISSING_TEST_COMMANDS

- Severity: `high`
- Title: Test commands are missing
- Finding: The file does not identify how agents should verify behavior.
- Recommendation: Add the focused and full test commands expected before completion.

### MISSING_BUILD_OR_LINT_COMMANDS

- Severity: `medium`
- Title: Build or lint commands are missing
- Finding: The file does not include build, lint, typecheck, or compile commands.
- Recommendation: Add the relevant build/lint/typecheck command for this repository.

### MISSING_CODING_RULES

- Severity: `medium`
- Title: Coding rules are missing
- Finding: The file does not explain local coding conventions.
- Recommendation: Add concise coding rules that tell agents how to preserve existing style.

### MISSING_SECURITY_RULES

- Severity: `high`
- Title: Security rules are missing
- Finding: The file does not give agents security constraints.
- Recommendation: Add rules for secrets, credentials, sensitive logs, auth, and permission boundaries.

### MISSING_FORBIDDEN_COMMANDS

- Severity: `high`
- Title: Forbidden or approval-required commands are missing
- Finding: The file does not list destructive commands that require explicit approval.
- Recommendation: Add a forbidden commands section with examples such as destructive filesystem, Git, database, and production commands.

### MISSING_DEPENDENCY_POLICY

- Severity: `medium`
- Title: Dependency install policy is missing
- Finding: The file does not define when agents may install or add dependencies.
- Recommendation: Add a dependency policy covering package manager choice, lockfiles, and approval expectations.

### MISSING_PR_CHECKLIST

- Severity: `medium`
- Title: Pull request checklist is missing
- Finding: The file does not describe expected final evidence for a PR or change summary.
- Recommendation: Add a PR checklist with validation evidence, risk notes, and rollback guidance.

### WEAK_ACTIONABILITY

- Severity: `medium`
- Title: Instructions are not actionable enough
- Finding: The file is short or lacks concrete commands/checklists that agents can follow.
- Recommendation: Add copyable commands, clear bullets, and explicit validation expectations.

## Passed Checks

No checks passed.
