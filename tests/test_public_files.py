from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "README_RU.md", "LICENSE", "CHANGELOG.md", "ROADMAP.md",
    "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", ".gitignore",
    ".env.example", "docs/INSTALL.md", "docs/INSTALL_RU.md",
    "docs/ARCHITECTURE.md", "docs/FEATURES.md", "docs/SECURITY.md",
    "docs/TROUBLESHOOTING.md", "docs/JOURNEY.md", "docs/SCREENSHOTS.md",
    "docs/INSPIRATION.md", "examples/config.example.yaml",
    "examples/servers.example.json", "examples/termux-boot.example.sh",
    "scripts/install.sh", "scripts/uninstall.sh", "scripts/backup.sh",
    "scripts/backup-status.py", "scripts/battery-status.py", "scripts/home-status.py",
    "scripts/nodes-status.py", "scripts/system-watch.py",
    "skills/home-status/SKILL.md", "skills/battery-status/SKILL.md",
    "skills/backup-status/SKILL.md", "skills/nodes-status/SKILL.md",
]


class PublicTreeTests(unittest.TestCase):
    def test_required_files_exist(self):
        missing = [item for item in REQUIRED if not (ROOT / item).is_file()]
        self.assertEqual(missing, [])

    def test_examples_are_valid_json(self):
        for name in ("examples/servers.example.json",):
            with (ROOT / name).open(encoding="utf-8") as handle:
                json.load(handle)

    def test_forbidden_runtime_files_are_absent(self):
        forbidden = {"auth.json", "config.yaml", "rclone.conf", ".env"}
        found = {path.name for path in ROOT.rglob("*") if path.is_file() and path.name in forbidden}
        self.assertEqual(found, set())

    def test_public_placeholders_exist(self):
        text = (ROOT / ".env.example").read_text(encoding="utf-8")
        self.assertIn("YOUR_TELEGRAM_BOT_TOKEN", text)
        self.assertIn("YOUR_BACKUP_DIRECTORY", text)


if __name__ == "__main__":
    unittest.main()
