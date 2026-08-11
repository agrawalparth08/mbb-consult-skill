# MBB Consult Agent Skill

`mbb-consult` is a portable [Agent Skill](https://agentskills.io/) for structuring management-consulting work. It combines hypothesis-led problem solving, issue trees, source selection, Pyramid Principle communication, executive recommendations, and a curated directory of consulting resources.

The same canonical skill works in Codex, Claude Code, Hermes Agent, OpenCode, and other clients that implement the Agent Skills standard. Ollama does not load skills natively, so this repository also generates an Ollama `Modelfile` containing the consulting instructions and resource catalog.

## What it helps with

- Consulting cases and case-interview preparation
- Issue trees, hypotheses, and analysis plans
- Market, company, and industry research
- Decision memos and executive recommendations
- Consulting decks and action-title storylines
- Structured learning plans for consulting skills

## Compatibility

| Harness | Support | Install target |
|---|---|---|
| OpenAI Codex | Native skill | `~/.codex/skills/mbb-consult` |
| Claude Code | Native skill | `~/.claude/skills/mbb-consult` |
| Hermes Agent | Native skill / direct GitHub install | `~/.hermes/skills/mbb-consult` |
| OpenCode | Native skill | `~/.config/opencode/skills/mbb-consult` |
| Other Agent Skills clients | Canonical `SKILL.md` bundle | Client-specific skills directory |
| Ollama | Generated model adapter | Ollama `Modelfile` |

## Quick install

Clone once, then run the installer for your harness:

```bash
git clone https://github.com/agrawalparth08/mbb-consult-skill.git
cd mbb-consult-skill
./install.sh codex
./install.sh claude
./install.sh hermes
./install.sh opencode
```

Run only the lines for the harnesses you use. Add `--force` to replace an existing installation. The installer copies the canonical `mbb-consult/` bundle; it does not maintain divergent harness-specific copies.

Hermes can also install the skill directly from GitHub:

```bash
hermes skills install agrawalparth08/mbb-consult-skill/mbb-consult
```

For a project-scoped install, copy or symlink `mbb-consult/` into the project location used by your harness, such as `.claude/skills/mbb-consult` or `.opencode/skills/mbb-consult`.

See [docs/compatibility.md](docs/compatibility.md) for update behavior, native discovery details, and generic installation.

## Ollama adapter

Generate a model blueprint from the canonical skill and its resource catalog:

```bash
python3 scripts/build_ollama_modelfile.py --model qwen3:8b
ollama create mbb-consult -f dist/ollama/Modelfile
ollama run mbb-consult
```

Change `--model` to any Ollama model you already use. The generator deliberately embeds the referenced catalog because Ollama itself has no on-demand `SKILL.md` loader or file-reading agent loop.

## Use

In a native skill harness, invoke it explicitly:

```text
Use mbb-consult to structure this market-entry decision and produce a five-slide, evidence-backed CEO recommendation.
```

The harness may also select the skill automatically for consulting cases, MBB research, issue trees, Pyramid Principle communication, and related management-consulting work. Slash-command syntax varies by client; Claude Code and Hermes support `/mbb-consult`.

## Contents

```text
mbb-consult/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    └── resources.md
docs/
└── compatibility.md
scripts/
└── build_ollama_modelfile.py
install.sh
```

`mbb-consult/` is the source of truth. `agents/openai.yaml` adds optional Codex UI metadata; standards-compliant clients ignore files they do not use.

## Source and attribution

The initial resource directory was transcribed from [Ananya's “Gold links” Instagram reel](https://www.instagram.com/reel/Dbxj6eaoxyH/) by [@__sortofthatgirl__](https://www.instagram.com/__sortofthatgirl__/). The skill resolves the reel's resource names to official or first-party destinations and adds operating guidance for consulting work.

## Disclaimer

This is an independent, unofficial project. It is not affiliated with, sponsored by, or endorsed by McKinsey & Company, Boston Consulting Group, Bain & Company, Harvard Business Review, or any other organization referenced in the skill.

The repository links to third-party material but does not redistribute it. Third-party names, trademarks, publications, and linked content remain the property of their respective owners. Verify current facts and page availability before relying on any linked material.

## License

The original skill instructions and repository documentation are available under the [MIT License](LICENSE). The license does not apply to third-party content linked from the resource catalog.
