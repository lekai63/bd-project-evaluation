import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "update_evidence_ledger.py"
)


class UpdateEvidenceLedgerTest(unittest.TestCase):
    def run_script(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
        )

    def load_ledger(self, path: Path):
        return json.loads(path.read_text(encoding="utf-8"))

    def test_creates_ledger_file_and_adds_claim(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "evidence-ledger.json"
            result = self.run_script(
                str(ledger),
                "--topic",
                "factbook",
                "--claim",
                "Current reimbursement status is pending",
                "--value",
                "pending",
                "--source-type",
                "local_primary",
                "--source-ref",
                "00_factbook/factbook.json",
                "--directness",
                "direct",
                "--notes",
                "Imported from local factbook",
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            payload = self.load_ledger(ledger)
            self.assertEqual(len(payload["claims"]), 1)
            claim = payload["claims"][0]
            self.assertEqual(claim["topic"], "factbook")
            self.assertEqual(claim["value"], "pending")
            self.assertEqual(claim["source_type"], "local_primary")
            self.assertEqual(claim["source_ref"], "00_factbook/factbook.json")
            self.assertEqual(claim["directness"], "direct")
            self.assertEqual(claim["notes"], "Imported from local factbook")
            self.assertIsInstance(claim["claim_id"], str)
            self.assertTrue(claim["claim_id"])

    def test_upserts_existing_claim_instead_of_duplicating(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "evidence-ledger.json"
            common_args = [
                str(ledger),
                "--claim-id",
                "reimbursement-status",
                "--topic",
                "factbook",
                "--claim",
                "Current reimbursement status",
                "--source-type",
                "official_web",
                "--source-ref",
                "https://example.com/reimbursement",
                "--directness",
                "direct",
            ]
            first = self.run_script(*common_args, "--value", "pending")
            second = self.run_script(
                *common_args,
                "--value",
                "approved",
                "--published-at",
                "2026-06-20T00:00:00+00:00",
            )

            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 0, second.stderr)
            payload = self.load_ledger(ledger)
            self.assertEqual(len(payload["claims"]), 1)
            claim = payload["claims"][0]
            self.assertEqual(claim["claim_id"], "reimbursement-status")
            self.assertEqual(claim["value"], "approved")
            self.assertEqual(claim["published_at"], "2026-06-20T00:00:00+00:00")

    def test_derived_claim_id_is_stable_for_same_claim(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "evidence-ledger.json"
            args = [
                str(ledger),
                "--topic",
                "research",
                "--claim",
                "Peak sales estimate in the base case",
                "--value-json",
                "120000000",
                "--source-type",
                "secondary",
                "--source-ref",
                "market-sizing.md",
                "--directness",
                "derived",
                "--time-sensitive",
            ]
            first = self.run_script(*args)
            second = self.run_script(*args)

            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 0, second.stderr)
            payload = self.load_ledger(ledger)
            self.assertEqual(len(payload["claims"]), 1)
            claim = payload["claims"][0]
            self.assertEqual(claim["value"], 120000000)
            self.assertTrue(claim["time_sensitive"])


if __name__ == "__main__":
    unittest.main()
