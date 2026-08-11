from __future__ import annotations

import importlib.util
import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "mbb-consult"


def load_generator():
    path = ROOT / "scripts" / "build_ollama_modelfile.py"
    spec = importlib.util.spec_from_file_location("build_ollama_modelfile", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PackageTests(unittest.TestCase):
    def test_canonical_bundle_has_required_files(self) -> None:
        skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill_text.startswith("---\n"))
        self.assertIn("\nname: mbb-consult\n", skill_text)
        self.assertIn("\ndescription:", skill_text)
        self.assertTrue((SKILL / "references" / "resources.md").is_file())

    def test_ollama_generator_embeds_instructions_and_resources(self) -> None:
        generator = load_generator()
        output = generator.build(SKILL, "qwen3:8b")
        self.assertIn("FROM qwen3:8b", output)
        self.assertIn('SYSTEM """', output)
        self.assertIn("# MBB Consult", output)
        self.assertIn("# MBB Consult resource catalog", output)

    def test_installer_targets_and_overwrite_guard(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            env = os.environ.copy()
            env["HOME"] = str(temp / "home")
            env.pop("CODEX_HOME", None)
            env.pop("HERMES_HOME", None)
            env.pop("XDG_CONFIG_HOME", None)

            expected = {
                "codex": temp / "home" / ".codex" / "skills" / "mbb-consult",
                "claude": temp / "home" / ".claude" / "skills" / "mbb-consult",
                "hermes": temp / "home" / ".hermes" / "skills" / "mbb-consult",
                "opencode": temp
                / "home"
                / ".config"
                / "opencode"
                / "skills"
                / "mbb-consult",
            }
            for harness, target in expected.items():
                subprocess.run(
                    [str(ROOT / "install.sh"), harness],
                    cwd=ROOT,
                    env=env,
                    check=True,
                    capture_output=True,
                    text=True,
                )
                self.assertTrue((target / "SKILL.md").is_file())

            refused = subprocess.run(
                [str(ROOT / "install.sh"), "codex"],
                cwd=ROOT,
                env=env,
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(refused.returncode, 0)
            self.assertIn("Refusing to replace", refused.stderr)

            subprocess.run(
                [str(ROOT / "install.sh"), "codex", "--force"],
                cwd=ROOT,
                env=env,
                check=True,
                capture_output=True,
                text=True,
            )

    def test_installer_refuses_to_overwrite_canonical_source(self) -> None:
        refused = subprocess.run(
            [str(ROOT / "install.sh"), "path", str(ROOT), "--force"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("canonical source", refused.stderr)


if __name__ == "__main__":
    unittest.main()
