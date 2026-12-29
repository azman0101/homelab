"""Exercise publication ordering with real local Git objects."""
from pathlib import Path
import subprocess
import tempfile
import unittest

CHECK = Path(__file__).resolve().parents[1] / "publication-current.sh"


class PublicationCurrent(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "test")
        self.git("config", "user.email", "test@example.org")
        self.change("db/Dockerfile", "FROM db:1@sha256:old")
        self.old = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def change(self, name, content="changed"):
        path = self.root / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(content)
        self.git("add", ".")
        self.git("commit", "-qm", name)

    def check(self, candidate, target="HEAD"):
        return subprocess.run(["bash", CHECK, "db", candidate, target],
                              cwd=self.root, capture_output=True, text=True)

    def test_older_job_cannot_overwrite_newer_publication(self):
        self.change("db/Dockerfile", "FROM db:2@sha256:new")
        self.assertEqual(self.check(self.old).stdout, "false\n")
        self.assertEqual(self.check("HEAD").stdout, "true\n")

    def test_same_version_new_digest(self):
        self.change("db/Dockerfile", "FROM db:1@sha256:new")
        self.assertEqual(self.check(self.old).stdout, "false\n")

    def test_generated_docs_and_unrelated_services(self):
        for path in ["db/README.md", ".github/badges/db.svg", "README.md", "cache/Dockerfile"]:
            self.change(path)
        self.assertEqual(self.check(self.old).stdout, "true\n")

    def test_changed_context_and_workflows(self):
        for path in ["db/go.sum", ".github/workflows/db.yml", ".github/workflows/build-image.yml"]:
            self.change(path)
            self.assertEqual(self.check("HEAD^").stdout, "false\n")

    def test_missing_revision_is_an_error(self):
        result = self.check("missing")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
