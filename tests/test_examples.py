import copy
import json
from pathlib import Path
import unittest
from examples.consume import consume
from examples.hermes_command import command

REPORT = json.loads((Path(__file__).parents[1] / "fixtures/robinhood-agreement.json").read_text())
HASH = REPORT["transaction_hash"]

class Examples(unittest.TestCase):
    def test_historical_report(self):
        result = consume(REPORT)
        self.assertEqual(result["state"], "corroborated_receipt")
        self.assertEqual(result["requested_native_value_wei"], "49322582864000")
        self.assertEqual(result["finality"], "not_evaluated")
    def test_disagreement_not_success(self):
        r = copy.deepcopy(REPORT)
        r["verdict"] = "provider_disagreement"
        self.assertEqual(consume(r)["state"], "uncertain")
    def test_single_provider_not_agreement(self):
        r = copy.deepcopy(REPORT)
        r["summary"]["observed_receipts"] = 1
        self.assertEqual(consume(r)["state"], "uncertain")
    def test_command(self):
        self.assertEqual(command(HASH), "/txevidence " + HASH + " robinhood")
    def test_invalid_hash(self):
        with self.assertRaises(ValueError):
            command("bad")
    def test_unsupported_chain(self):
        with self.assertRaises(ValueError):
            command(HASH, "unknown")

if __name__ == "__main__":
    unittest.main()
