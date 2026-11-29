import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'install.py'

class InstallerTests(unittest.TestCase):
    def run_cli(self, root, answers):
        return subprocess.run([sys.executable, str(SCRIPT), '--project', str(root)], input=answers, text=True, capture_output=True, check=True)

    def test_install_multiple_agents(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.run_cli(root, '1,2,3,4\n1\ny\n')
            for folder in ('.agents', '.claude', '.gemini'):
                path = root / folder / 'skills/crivo'
                self.assertTrue((path / 'SKILL.md').is_file())
                self.assertTrue((path / 'references/approval.md').is_file())
                self.assertTrue((path / 'scripts/render_report.py').is_file())
    def test_decline_no_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.run_cli(root, '1\n1\nn\n')
            self.assertEqual(list(root.iterdir()), [])
    def test_existing_install_untouched(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dest = root / '.agents/skills/crivo'
            dest.mkdir(parents=True)
            (dest / 'SKILL.md').write_text('existing')
            result = self.run_cli(root, '1\n1\ny\n')
            self.assertIn('[SKIP]', result.stdout)
            self.assertEqual((dest / 'SKILL.md').read_text(), 'existing')
    def test_custom_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.run_cli(root, f'5\n{root / "custom skills"}\ny\n')
            self.assertTrue((root / 'custom skills/crivo/SKILL.md').is_file())
    def test_cancel_at_menu(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.run_cli(root, '0\n')
            self.assertEqual(list(root.iterdir()), [])
    def test_global_install_isolated_home(self):
        import os
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            env = dict(os.environ, HOME=str(root), USERPROFILE=str(root))
            subprocess.run([sys.executable, str(SCRIPT), '--project', str(root)], input='1,2,4\n2\ny\n', text=True, capture_output=True, check=True, env=env)
            for p in ('.agents/skills', '.claude/skills', '.gemini/config/skills'):
                self.assertTrue((root / p / 'crivo/SKILL.md').is_file())

if __name__ == '__main__': unittest.main()
