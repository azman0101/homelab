"""Reproduce out-of-order publication and a rejected push without GitHub."""
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]
DIGEST = "sha256:" + "a" * 64


class WriterTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.remote = self.root / "remote.git"
        self.repo = self.root / "writer"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "test")
        self.git("config", "user.email", "test@example.org")
        (self.repo / "scripts").mkdir()
        for script in ("reconcile-publication.sh", "publication-current.sh", "update-image-ref.sh"):
            shutil.copy2(SCRIPTS / script, self.repo / "scripts")
        db = self.repo / "db"
        db.mkdir()
        (db / "Dockerfile").write_text("FROM scratch AS build\nFROM db:2@sha256:new\n")
        (db / "README.md").write_text("## Upstream image\n\n```\ndb:1\n```\n")
        (self.repo / "README.md").write_text("| badge | [db](./db) | DB | v1 | v2 | old |\n")
        self.git("add", ".")
        self.git("commit", "-qm", "initial")
        self.sha = self.git("rev-parse", "HEAD")
        self.git("clone", "-q", "--bare", ".", str(self.remote))
        self.git("remote", "add", "origin", str(self.remote))

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    def publish(self, digest=DIGEST, success=True):
        env = dict(os.environ, GITHUB_SHA=self.sha, GITHUB_REPOSITORY_OWNER="test",
                   SERVICE="db", VERSION="v2", DIGEST=digest)
        proc = subprocess.run(["bash", "scripts/reconcile-publication.sh"], cwd=self.repo,
                              env=env, text=True, capture_output=True, timeout=30)
        self.assertEqual(proc.returncode == 0, success, proc.stderr)
        return proc

    def read(self, path="README.md"):
        return self.git("--git-dir", str(self.remote), "show", "main:" + path)

    def test_digest_and_upstream_are_idempotent(self):
        self.publish()
        self.assertIn(f"| v2 | — | `ghcr.io/test/db:v2@{DIGEST}`", self.read())
        self.assertIn("db:2@sha256:new", self.read("db/README.md"))
        first = self.git("rev-parse", "HEAD")
        self.publish()
        self.assertEqual(first, self.git("rev-parse", "HEAD"))

    def test_old_build_cannot_replace_new_pin(self):
        (self.repo / "db/Dockerfile").write_text("FROM db:3@sha256:next\n")
        self.git("commit", "-qam", "advance")
        self.git("push", "-q", "origin", "main")
        self.publish()
        self.assertIn("| v1 | v3 | old |", self.read())
        self.assertIn("db:3@sha256:next", self.read("db/README.md"))

    def test_invalid_digest_fails_closed(self):
        self.publish("bad", success=False)
        self.assertIn("| v1 | v2 | old |", self.read())

    def test_concurrent_main_commit_survives_retry(self):
        # A second checkout advances main just before the first push.
        rival = self.root / "rival"
        self.git("clone", "-q", str(self.remote), str(rival))
        hook = self.repo / ".git/hooks/pre-push"
        hook.write_text("""#!/bin/sh
set -eu
rm "$0"
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
cd ../rival
echo rival >>README.md
git -c user.email=test@example.org -c user.name=test commit -qam rival
git push -q origin main
""")
        hook.chmod(0o755)
        result = self.publish()
        self.assertIn("rejected", result.stderr)
        self.assertIn("rival", self.read())
        self.assertIn(DIGEST, self.read())

    def test_empty_badge_response_keeps_existing_badge(self):
        spec = importlib.util.spec_from_file_location("badges", SCRIPTS / "update-publication-badges.py")
        badges = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(badges)
        badge = self.repo / ".github/badges/db.svg"
        badge.parent.mkdir(parents=True)
        badge.write_text("previous")
        old = Path.cwd()
        self.addCleanup(os.chdir, old)
        os.chdir(self.repo)
        with patch.object(badges, "request", return_value={"workflow_runs": []}):
            badges.main()
        self.assertEqual(badge.read_text(), "previous")
