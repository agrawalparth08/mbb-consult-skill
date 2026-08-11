# MBB Consult for Codex

`mbb-consult` is a portable Codex skill for structuring management-consulting work. It combines hypothesis-led problem solving, issue trees, source selection, Pyramid Principle communication, executive recommendations, and a curated directory of consulting resources.

## What it helps with

- Consulting cases and case-interview preparation
- Issue trees, hypotheses, and analysis plans
- Market, company, and industry research
- Decision memos and executive recommendations
- Consulting decks and action-title storylines
- Structured learning plans for consulting skills

## Install

Clone this repository and copy the skill into the Codex skills directory:

```bash
git clone https://github.com/agrawalparth08/mbb-consult-skill.git
cp -R mbb-consult-skill/mbb-consult "${CODEX_HOME:-$HOME/.codex}/skills/"
```

Restart Codex if the skill does not appear immediately.

## Use

Invoke the skill explicitly:

```text
Use $mbb-consult to structure this market-entry decision and produce a five-slide, evidence-backed CEO recommendation.
```

Codex may also select the skill automatically for consulting cases, MBB research, issue trees, Pyramid Principle communication, and related management-consulting work.

## Contents

```text
mbb-consult/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    └── resources.md
```

## Source and attribution

The initial resource directory was transcribed from [Ananya's “Gold links” Instagram reel](https://www.instagram.com/reel/Dbxj6eaoxyH/) by [@__sortofthatgirl__](https://www.instagram.com/__sortofthatgirl__/). The skill resolves the reel's resource names to official or first-party destinations and adds operating guidance for consulting work.

## Disclaimer

This is an independent, unofficial project. It is not affiliated with, sponsored by, or endorsed by McKinsey & Company, Boston Consulting Group, Bain & Company, Harvard Business Review, or any other organization referenced in the skill.

The repository links to third-party material but does not redistribute it. Third-party names, trademarks, publications, and linked content remain the property of their respective owners. Verify current facts and page availability before relying on any linked material.

## License

The original skill instructions and repository documentation are available under the [MIT License](LICENSE). The license does not apply to third-party content linked from the resource catalog.
