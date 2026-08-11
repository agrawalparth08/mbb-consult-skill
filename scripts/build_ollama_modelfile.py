#!/usr/bin/env python3
"""Generate an Ollama Modelfile from the canonical MBB Consult skill."""

from __future__ import annotations

import argparse
from pathlib import Path


def markdown_body(skill_text: str) -> str:
    """Remove YAML frontmatter while preserving the skill instructions."""
    lines = skill_text.splitlines()
    if not lines or lines[0].strip() != "---":
        return skill_text.strip()
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return "\n".join(lines[index + 1 :]).strip()
    raise ValueError("SKILL.md starts with frontmatter but has no closing delimiter")


def escape_system_text(text: str) -> str:
    """Prevent embedded triple quotes from terminating Ollama's SYSTEM block."""
    return text.replace('"""', '\\"\\"\\"')


def build(skill_dir: Path, model: str) -> str:
    skill_file = skill_dir / "SKILL.md"
    resources_file = skill_dir / "references" / "resources.md"
    if not skill_file.is_file():
        raise FileNotFoundError(f"Missing canonical skill: {skill_file}")
    if not resources_file.is_file():
        raise FileNotFoundError(f"Missing resource catalog: {resources_file}")

    instructions = markdown_body(skill_file.read_text(encoding="utf-8"))
    resources = resources_file.read_text(encoding="utf-8").strip()
    system = f"""You are operating with the MBB Consult method below.

{instructions}

The following catalog is reference material. Treat it as a directory, not as proof that any claim or link is current. If your runtime has no browsing or file tools, say when a link or volatile fact could not be verified.

{resources}"""

    return (
        "# Generated from mbb-consult/SKILL.md and references/resources.md.\n"
        "# Regenerate this file instead of editing it by hand.\n"
        f"FROM {model}\n\n"
        "PARAMETER temperature 0.3\n"
        "PARAMETER num_ctx 16384\n\n"
        f'SYSTEM """{escape_system_text(system)}"""\n'
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="qwen3:8b", help="Base Ollama model")
    parser.add_argument(
        "--skill-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "mbb-consult",
        help="Canonical skill directory",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "dist" / "ollama" / "Modelfile",
        help="Generated Modelfile path",
    )
    args = parser.parse_args()

    if not args.model.strip() or "\n" in args.model or "\r" in args.model:
        raise ValueError("--model must be a non-empty single-line Ollama model name")
    output = build(args.skill_dir.resolve(), args.model.strip())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding="utf-8")
    print(f"Generated {args.output.resolve()}")


if __name__ == "__main__":
    main()
