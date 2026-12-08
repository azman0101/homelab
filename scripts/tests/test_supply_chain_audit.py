"""Regression tests for the fail-closed supply-chain auditor."""
from datetime import date
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    'supply_chain_audit', ROOT / 'scripts/supply-chain-audit.py'
)
audit_module = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = audit_module
SPEC.loader.exec_module(audit_module)


def policy(active=True, review_after='2026-12-15'):
    return {
        'schema_version': 1,
        'incidents': [{
            'id': 'HCSEC-2026-64',
            'status': 'active' if active else 'resolved',
            'enforcement': 'block',
            'review_after': review_after,
            'affected': {
                'container_namespaces': ['hashicorp'],
                'terraform_provider_namespaces': ['hashicorp'],
                'github_owners': ['hashicorp'],
                'download_hosts': ['releases.hashicorp.com'],
            },
            'indicators': [
                {'type': 'ipv4', 'value': '154.192.25.' + '245'},
                {'type': 'domain', 'value': 'euploading.' + 'com'},
            ],
        }],
    }


class Repository:
    def __init__(self, policy_data=None):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.write('.github/supply-chain-policy.json', json.dumps(policy_data or policy()))

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
        return path

    def audit(self, *extra, at=date(2026, 12, 8)):
        return audit_module.audit(
            self.root, self.root / '.github/supply-chain-policy.json', extra, at
        )[3]

    def close(self):
        self.temporary.cleanup()


class SupplyChainAuditTests(unittest.TestCase):
    def setUp(self):
        self.repo = Repository()

    def tearDown(self):
        self.repo.close()

    def codes(self, findings):
        return {finding.code for finding in findings}

    def test_digest_pinned_container_and_sha_pinned_action_pass(self):
        self.repo.write(
            'app/Dockerfile',
            'FROM example/app:1.2.3@sha256:' + 'a' * 64 + '\n',
        )
        self.repo.write(
            '.github/workflows/check.yml',
            'steps:\n  - uses: example/check@' + 'b' * 40 + '\n',
        )
        self.assertEqual(self.repo.audit(), [])

    def test_mutable_container_and_action_references_fail(self):
        self.repo.write('app/Dockerfile', 'FROM example/app:latest\n')
        self.repo.write('.github/workflows/check.yml', 'steps:\n  - uses: example/check@v1\n')
        self.assertEqual(
            self.codes(self.repo.audit()),
            {'CONTAINER_NOT_DIGEST_PINNED', 'ACTION_NOT_SHA_PINNED'},
        )

    def test_dynamic_container_reference_fails_closed(self):
        self.repo.write(
            'app/Dockerfile',
            'ARG IMAGE=example/app:1.2.3\nFROM ${IMAGE}@sha256:' + 'a' * 64 + '\n',
        )
        self.assertIn('CONTAINER_DYNAMIC_REFERENCE', self.codes(self.repo.audit()))

    def test_active_incident_blocks_all_structured_dependency_channels(self):
        self.repo.write(
            'vault/Dockerfile',
            'FROM hashicorp/vault:1.0@sha256:' + 'c' * 64 + '\n',
        )
        self.repo.write(
            '.github/workflows/terraform.yml',
            'steps:\n  - uses: hashicorp/setup-terraform@' + 'd' * 40 + '\n',
        )
        self.repo.write(
            'infra/main.tf',
            'terraform { required_providers { aws = { source = "hashicorp/aws" } } }\n',
        )
        self.repo.write(
            'infra/.terraform.lock.hcl',
            'provider "registry.terraform.io/hashicorp/aws" {\n'
            '  version = "6.0.0"\n  hashes = ["h1:test", "zh:test"]\n}\n',
        )
        self.repo.write(
            'install.sh',
            'curl -fL https://releases.hashicorp.com/terraform/file.zip\nsha256sum -c file.sha256\n',
        )
        self.assertTrue({
            'INCIDENT_CONTAINER_BLOCKED',
            'INCIDENT_ACTION_BLOCKED',
            'INCIDENT_TERRAFORM_PROVIDER_BLOCKED',
            'INCIDENT_DOWNLOAD_BLOCKED',
        }.issubset(self.codes(self.repo.audit())))

    def test_terraform_provider_requires_complete_lock(self):
        self.repo.close()
        self.repo = Repository(policy(active=False))
        self.repo.write(
            'infra/main.tf',
            'terraform { required_providers { random = { source = "hashicorp/random" } } }\n',
        )
        self.assertIn('TERRAFORM_LOCK_MISSING', self.codes(self.repo.audit()))
        self.repo.write(
            'infra/.terraform.lock.hcl',
            'provider "registry.terraform.io/hashicorp/random" {\n'
            '  version = "3.7.2"\n  hashes = ["h1:test"]\n}\n',
        )
        self.assertIn('TERRAFORM_LOCK_HASHES_INCOMPLETE', self.codes(self.repo.audit()))
        self.repo.write(
            'infra/.terraform.lock.hcl',
            'provider "registry.terraform.io/hashicorp/random" {\n'
            '  version = "3.7.2"\n  hashes = ["h1:test", "zh:test"]\n}\n',
        )
        self.assertEqual(self.repo.audit(), [])

    def test_raw_and_defanged_iocs_are_found_in_external_logs(self):
        logs = self.repo.write(
            'exported-logs/proxy.log',
            'connect 154.192.25[.]' + '245\nDNS euploading.' + 'com\n',
        )
        findings = audit_module.audit(
            self.repo.root,
            self.repo.root / '.github/supply-chain-policy.json',
            [logs],
            date(2026, 12, 8),
        )[3]
        matches = [finding for finding in findings if finding.code == 'IOC_MATCH']
        # The tracked copy and the explicitly supplied log are both scanned.
        self.assertGreaterEqual(len(matches), 2)
        self.assertEqual({finding.line for finding in matches}, {1, 2})

    def test_stdin_log_is_scanned(self):
        findings = audit_module.audit(
            self.repo.root,
            self.repo.root / '.github/supply-chain-policy.json',
            today=date(2026, 12, 8),
            stdin_text='connection to euploading.' + 'com denied\n',
        )[3]
        matches = [finding for finding in findings if finding.code == 'IOC_MATCH']
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].path, '<stdin>')

    def test_policy_file_does_not_match_its_own_iocs(self):
        self.assertNotIn('IOC_MATCH', self.codes(self.repo.audit()))

    def test_review_deadline_fails_closed(self):
        findings = self.repo.audit(at=date(2026, 12, 16))
        self.assertIn('INCIDENT_REVIEW_OVERDUE', self.codes(findings))

    def test_official_hashicorp_download_needs_checksum_even_after_resolution(self):
        self.repo.close()
        self.repo = Repository(policy(active=False))
        self.repo.write(
            'install.sh',
            'curl -fL https://releases.hashicorp.com/terraform/file.zip -o file.zip\n',
        )
        self.assertIn('HASHICORP_DOWNLOAD_NOT_VERIFIED', self.codes(self.repo.audit()))


if __name__ == '__main__':
    unittest.main()
