import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


from agentic_guard.agents_md import analyze_agents_md, render_json, render_markdown
from agentic_guard.cli import main


class AgentsMdLintTests(unittest.TestCase):
    def test_missing_agents_md_reports_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "AGENTS.md"

            report = analyze_agents_md(target)

        self.assertEqual(report.path, str(target))
        self.assertEqual(report.score, 0)
        self.assertEqual(report.grade, "missing")
        self.assertTrue(report.findings)
        self.assertEqual(report.findings[0].code, "AGENTS_MD_MISSING")
        self.assertEqual(report.findings[0].severity, "high")

    def test_weak_agents_md_gets_low_score_and_missing_section_findings(self):
        target = ROOT / "tests" / "fixtures" / "weak_AGENTS.md"

        report = analyze_agents_md(target)

        self.assertLess(report.score, 50)
        finding_codes = {finding.code for finding in report.findings}
        self.assertIn("MISSING_TEST_COMMANDS", finding_codes)
        self.assertIn("MISSING_SECURITY_RULES", finding_codes)
        self.assertIn("MISSING_DEPENDENCY_POLICY", finding_codes)
        self.assertIn("WEAK_ACTIONABILITY", finding_codes)

    def test_strong_agents_md_gets_high_score_and_no_high_findings(self):
        target = ROOT / "tests" / "fixtures" / "strong_AGENTS.md"

        report = analyze_agents_md(target)

        self.assertGreaterEqual(report.score, 85)
        self.assertEqual(report.grade, "strong")
        self.assertFalse(
            [finding for finding in report.findings if finding.severity == "high"]
        )

    def test_markdown_report_labels_score_as_heuristic_readiness(self):
        target = ROOT / "tests" / "fixtures" / "weak_AGENTS.md"

        markdown = render_markdown(analyze_agents_md(target))

        self.assertIn("Heuristic Readiness Score", markdown)
        self.assertIn("This is not a formal security audit", markdown)
        self.assertIn("## Findings", markdown)

    def test_passed_checks_use_positive_names(self):
        target = ROOT / "tests" / "fixtures" / "strong_AGENTS.md"

        markdown = render_markdown(analyze_agents_md(target))

        self.assertIn("- HAS_TEST_COMMANDS", markdown)
        self.assertNotIn("- MISSING_TEST_COMMANDS", markdown)

    def test_cli_outputs_json_for_agents_md_lint(self):
        target = ROOT / "tests" / "fixtures" / "weak_AGENTS.md"
        stdout = io.StringIO()

        with redirect_stdout(stdout):
            exit_code = main(["agents-md", "lint", str(target), "--format", "json"])

        payload = json.loads(stdout.getvalue())
        self.assertEqual(exit_code, 1)
        self.assertEqual(payload["path"], str(target))
        self.assertIn("score", payload)
        self.assertIn("findings", payload)
        self.assertTrue(payload["summary"]["disclaimer"].startswith("Heuristic"))

    def test_cli_defaults_to_markdown_for_agents_md_lint(self):
        target = ROOT / "tests" / "fixtures" / "strong_AGENTS.md"
        stdout = io.StringIO()

        with redirect_stdout(stdout):
            exit_code = main(["agents-md", "lint", str(target)])

        self.assertEqual(exit_code, 0)
        self.assertIn("# AGENTS.md Doctor Report", stdout.getvalue())


class JsonRenderingTests(unittest.TestCase):
    def test_json_renderer_returns_valid_pretty_json(self):
        target = ROOT / "tests" / "fixtures" / "strong_AGENTS.md"

        payload = json.loads(render_json(analyze_agents_md(target)))

        self.assertEqual(payload["grade"], "strong")
        self.assertIsInstance(payload["findings"], list)


if __name__ == "__main__":
    unittest.main()
