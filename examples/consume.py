"""Conservative display of evidence; never place or authorize a transaction."""
import argparse
import json
from pathlib import Path

def consume(report):
    summary = report["summary"]
    if (
        report.get("verdict") == "provider_agreement"
        and summary.get("verdict") == "provider_agreement"
        and summary.get("observed_receipts", 0) >= 2
        and summary.get("receipt_status") in {"success", "failed"}
    ):
        return {
            "state": "corroborated_receipt",
            "receipt_status": summary["receipt_status"],
            "requested_native_value_wei": summary["transaction_value_wei"],
            "finality": "not_evaluated",
            "statement": "Provider observations agree on the receipt. This does not establish token or bridge delivery.",
        }
    return {
        "state": "uncertain",
        "receipt_status": None,
        "requested_native_value_wei": None,
        "finality": "not_evaluated",
        "statement": "Do not infer transaction failure, success, or delivery from incomplete or conflicting observations.",
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    print(json.dumps(consume(json.loads(args.report.read_text())), indent=2))

if __name__ == "__main__":
    main()
