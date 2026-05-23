import argparse
import json

from .mimo import build_evidence, build_mimo_prompt, validate_signal_citations
from .parser import load_case
from .reporter import build_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit vendor invoices for payment fraud and approval risk.")
    parser.add_argument("case", help="JSON invoice case file")
    parser.add_argument("--prompt", action="store_true", help="print MiMo payment-risk prompt")
    args = parser.parse_args()

    invoice, vendor, history = load_case(args.case)
    report = build_report(invoice, vendor, history)
    if args.prompt:
        print(build_mimo_prompt(invoice, vendor, report))
        return
    payload = report.as_dict()
    payload["citation_errors"] = validate_signal_citations(report, set(build_evidence(invoice, vendor)))
    print(json.dumps(payload, indent=2))
