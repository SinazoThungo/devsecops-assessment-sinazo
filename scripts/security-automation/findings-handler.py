import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REPORTS = {
    "semgrep": ROOT / "reports/sast.json",
    "trivy": ROOT / "reports/dependencies.json"
}

SEVERITIES = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN"]


def evaluate(scanner):

    report = json.loads(REPORTS[scanner].read_text())

    # Extract severity from scanner report
    if scanner == "semgrep":

        if report["errors"]:
            raise RuntimeError("Semgrep scanning errors detected")

        severities = [
            finding["extra"]["severity"].upper()
            for finding in report["results"]
        ]

    elif scanner == "trivy":

        severities = [
            finding["Severity"].upper()
            for result in report["Results"]
            for finding in (result.get("Vulnerabilities") or [])
        ]

    # Map Semgrep severity labels
    mapping = {
        "ERROR": "HIGH",
        "WARNING": "MEDIUM",
        "INFO": "LOW"
    }

    counts = Counter(
        mapping.get(severity, severity)
        for severity in severities
    )

    # Validate severity classifications
    if set(counts) - set(SEVERITIES):
        raise ValueError("Unexpected severity classification")

    # Print severity summary
    print(f"\nScanner: {scanner}")
    print(f"Total findings: {sum(counts.values())}")

    for severity in SEVERITIES:
        print(f"{severity}: {counts[severity]}")

    # Evaluate security policy
    blocking = counts["CRITICAL"] + counts["HIGH"]
    warnings = counts["MEDIUM"] + counts["LOW"] + counts["UNKNOWN"]

    if warnings:
        print(f"::warning::{warnings} advisory findings detected.")

    if blocking:
        print(f"::error::{blocking} blocking findings detected.")
        print("SECURITY STATUS: FAIL")
        return 1

    if warnings:
        print("SECURITY STATUS: WARN")
    else:
        print("SECURITY STATUS: PASS")

    return 0


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--scanner",
        choices=["semgrep", "trivy"],
        required=True
    )

    args = parser.parse_args()

    try:
        sys.exit(evaluate(args.scanner))

    except Exception as error:
        print(f"::error::Security evaluation failed: {type(error).__name__}")
        sys.exit(2)