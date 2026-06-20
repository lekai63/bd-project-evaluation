import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "import_evidence_claims.py"
)


class ImportEvidenceClaimsTest(unittest.TestCase):
    def run_script(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
        )

    def load_json(self, path: Path):
        return json.loads(path.read_text(encoding="utf-8"))

    def test_imports_critical_claims_with_defaults(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "evidence-ledger.json"
            payload = Path(tmp) / "claims.json"
            payload.write_text(
                json.dumps(
                    {
                        "critical_claims": [
                            {
                                "claim": "Base-case peak sales estimate",
                                "value": 120000000,
                                "notes": "Scenario midpoint",
                            },
                            {
                                "claim": "Guideline inclusion remains absent",
                                "value": "absent",
                                "time_sensitive": True,
                            },
                        ]
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            result = self.run_script(
                str(ledger),
                str(payload),
                "--default-topic",
                "research",
                "--default-source-type",
                "secondary",
                "--default-source-ref",
                "10_research/market-sizing.md",
                "--default-directness",
                "derived",
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads(result.stdout)
            self.assertEqual(summary["created"], 2)
            ledger_payload = self.load_json(ledger)
            self.assertEqual(len(ledger_payload["claims"]), 2)
            self.assertEqual(
                {claim["source_ref"] for claim in ledger_payload["claims"]},
                {"10_research/market-sizing.md"},
            )

    def test_upserts_existing_claims_by_claim_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "evidence-ledger.json"
            ledger.write_text(
                json.dumps(
                    {
                        "claims": [
                            {
                                "claim_id": "policy-status",
                                "topic": "research",
                                "claim": "Reimbursement status",
                                "value": "pending",
                                "source_type": "official_web",
                                "source_ref": "https://example.com/policy",
                                "accessed_at": "2026-06-20T00:00:00+00:00",
                                "published_at": None,
                                "directness": "direct",
                                "time_sensitive": True,
                                "disputed": False,
                                "notes": "",
                            }
                        ]
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            payload = Path(tmp) / "claims.json"
            payload.write_text(
                json.dumps(
                    [
                        {
                            "claim_id": "policy-status",
                            "topic": "research",
                            "claim": "Reimbursement status",
                            "value": "approved",
                            "source_type": "official_web",
                            "source_ref": "https://example.com/policy",
                            "directness": "direct",
                            "published_at": "2026-06-21T00:00:00+00:00",
                        }
                    ],
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            result = self.run_script(str(ledger), str(payload))

            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads(result.stdout)
            self.assertEqual(summary["updated"], 1)
            ledger_payload = self.load_json(ledger)
            self.assertEqual(len(ledger_payload["claims"]), 1)
            claim = ledger_payload["claims"][0]
            self.assertEqual(claim["value"], "approved")
            self.assertEqual(claim["published_at"], "2026-06-21T00:00:00+00:00")

    def test_fails_when_required_fields_missing_after_defaults(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "evidence-ledger.json"
            payload = Path(tmp) / "claims.json"
            payload.write_text(
                json.dumps(
                    {"critical_claims": [{"claim": "Missing metadata", "value": "x"}]},
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            result = self.run_script(
                str(ledger),
                str(payload),
                "--default-topic",
                "research",
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("source_type", result.stderr)


if __name__ == "__main__":
    unittest.main()
