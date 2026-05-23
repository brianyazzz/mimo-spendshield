from mimo_spendshield.mimo import build_evidence, build_mimo_prompt, validate_signal_citations
from mimo_spendshield.parser import load_case
from mimo_spendshield.reporter import build_report


def test_report_holds_risky_payment():
    invoice, vendor, history = load_case("examples/risky_invoice.json")
    report = build_report(invoice, vendor, history)
    assert report.decision == "HOLD"
    assert report.score < 55


def test_prompt_uses_invoice_evidence_ids():
    invoice, vendor, history = load_case("examples/risky_invoice.json")
    report = build_report(invoice, vendor, history)
    prompt = build_mimo_prompt(invoice, vendor, report)
    assert "E_bank_account" in prompt
    assert "Every claim must cite only" in prompt


def test_signal_citations_validate():
    invoice, vendor, history = load_case("examples/risky_invoice.json")
    report = build_report(invoice, vendor, history)
    assert validate_signal_citations(report, set(build_evidence(invoice, vendor))) == []
