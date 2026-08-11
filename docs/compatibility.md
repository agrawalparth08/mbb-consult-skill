# Harness compatibility

The portable unit in this repository is the `mbb-consult/` directory. Its `SKILL.md` follows the Agent Skills specification and references supporting material with paths relative to the skill root.

## Native Agent Skills clients

### OpenAI Codex

Install globally:

```bash
./install.sh codex
```

This copies the bundle to `${CODEX_HOME:-$HOME/.codex}/skills/mbb-consult`.

### Claude Code

Install globally:

```bash
./install.sh claude
```

This copies the bundle to `~/.claude/skills/mbb-consult`. Claude Code also discovers project skills under `.claude/skills/<name>/SKILL.md` and can invoke this one as `/mbb-consult`.

### Hermes Agent

Install directly from GitHub:

```bash
hermes skills install agrawalparth08/mbb-consult-skill/mbb-consult
```

Or install a local checkout:

```bash
./install.sh hermes
```

The local target is `${HERMES_HOME:-$HOME/.hermes}/skills/mbb-consult`. Hermes follows the Agent Skills standard and loads referenced files progressively.

### OpenCode

Install globally:

```bash
./install.sh opencode
```

This copies the bundle to `${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills/mbb-consult`. OpenCode also discovers project skills under `.opencode/skills`, `.claude/skills`, and `.agents/skills`.

## Generic Agent Skills client

For any client implementing the Agent Skills standard, copy the entire bundle, not only `SKILL.md`:

```bash
./install.sh path /absolute/path/to/the/client/skills
```

The result will be `/absolute/path/to/the/client/skills/mbb-consult/SKILL.md` with its referenced files intact.

## Ollama

Ollama is a model runtime. Its `Modelfile` supports a persistent `SYSTEM` instruction, but Ollama alone does not discover Agent Skills or retrieve referenced files on demand.

Generate an Ollama-compatible blueprint:

```bash
python3 scripts/build_ollama_modelfile.py --model qwen3:8b
ollama create mbb-consult -f dist/ollama/Modelfile
```

Options:

```text
--model MODEL       Base Ollama model (default: qwen3:8b)
--output PATH       Output path (default: dist/ollama/Modelfile)
--skill-dir PATH    Canonical skill directory (default: mbb-consult)
```

The generated `SYSTEM` block contains the skill instructions and resource catalog. Regenerate it after updating the canonical skill.

## Updating

Pull the latest repository changes and rerun the relevant installer. Existing copies are protected by default:

```bash
git pull
./install.sh claude --force
```

For Hermes installations made through its skills hub, use Hermes' own update commands so it can verify provenance and scan the bundle.

## Sources for these conventions

- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
- [Hermes Agent skills documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/)
- [OpenCode Agent Skills documentation](https://opencode.ai/docs/skills/)
- [Ollama Modelfile reference](https://docs.ollama.com/modelfile)
