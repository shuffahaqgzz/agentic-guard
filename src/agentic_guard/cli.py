from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Sequence

from .agents_md import analyze_agents_md, render_json, render_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agentic-guard",
        description="Heuristic repository-readiness guardrails for AI coding agents.",
    )
    subcommands = parser.add_subparsers(dest="command")

    agents_md = subcommands.add_parser(
        "agents-md",
        help="Inspect AGENTS.md instruction quality.",
    )
    agents_md_subcommands = agents_md.add_subparsers(dest="agents_md_command")

    lint = agents_md_subcommands.add_parser(
        "lint",
        help="Lint an AGENTS.md file and report readiness findings.",
    )
    lint.add_argument(
        "path",
        nargs="?",
        default="AGENTS.md",
        help="Path to AGENTS.md. Defaults to ./AGENTS.md.",
    )
    lint.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format. Defaults to markdown.",
    )
    lint.set_defaults(handler=_handle_agents_md_lint)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    handler = getattr(args, "handler", None)
    if handler is None:
        parser.print_help()
        return 2

    return handler(args)


def _handle_agents_md_lint(args: argparse.Namespace) -> int:
    report = analyze_agents_md(Path(args.path))
    if args.format == "json":
        sys.stdout.write(render_json(report))
    else:
        sys.stdout.write(render_markdown(report))

    if report.grade == "missing":
        return 2
    if report.score < 85:
        return 1
    return 0
