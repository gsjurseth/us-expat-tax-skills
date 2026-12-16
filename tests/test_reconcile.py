"""Tests for skills/us_expat_tax/scripts/reconcile.py (synthetic data only)."""
import importlib.util
from decimal import Decimal
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1]
          / "skills/us_expat_tax/scripts/reconcile.py")
spec = importlib.util.spec_from_file_location("reconcile", SCRIPT)
reconcile_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reconcile_mod)


def run(rows, threshold="1"):
    return reconcile_mod.reconcile(rows, Decimal(threshold))


def test_one_sided_reconstructed_is_flagged():
    lines, stats = run([{"form": "8949", "line": "", "item": "Gain",
                         "reconstructed_usd": "4200.00", "filed_usd": ""}])
    assert stats["one_sided"] == 1
    assert any("ONLY IN RECONSTRUCTED" in line for line in lines)


def test_one_sided_filed_is_flagged():
    lines, stats = run([{"form": "1040", "line": "25", "item": "Withholding",
                         "reconstructed_usd": "", "filed_usd": "900"}])
    assert stats["one_sided"] == 1
    assert any("ONLY IN FILED" in line for line in lines)


def test_both_blank_is_unused_template_row():
    lines, stats = run([{"form": "1040", "line": "1a", "item": "Wages",
                         "reconstructed_usd": "", "filed_usd": ""}])
    assert stats["both_blank"] == 1 and lines == []


def test_difference_above_threshold_shown():
    lines, stats = run([{"form": "1040", "line": "24", "item": "Total tax",
                         "reconstructed_usd": "1000", "filed_usd": "900",
                         "category": "arithmetic"}])
    assert stats["compared"] == 1 and stats["shown"] == 1
    assert "+100.00" in lines[0]


def test_malformed_cell_reported_with_row_number_not_abort():
    lines, stats = run([
        {"form": "1040", "line": "1a", "item": "Wages",
         "reconstructed_usd": "not-a-number", "filed_usd": "5"},
        {"form": "1040", "line": "24", "item": "Total tax",
         "reconstructed_usd": "1000", "filed_usd": "900"},
    ])
    assert stats["malformed"] == 1
    assert any(line.startswith("Row 2") for line in lines)
    assert stats["compared"] == 1  # later rows still processed


def test_conversion_units_per_usd():
    row = {"original_amount": "110000", "exchange_rate": "11.00",
           "rate_convention": "units_per_usd"}
    assert reconcile_mod.converted_usd(row) == Decimal("10000")


def test_conversion_usd_per_unit_and_mismatch_flagged():
    lines, stats = run([{
        "form": "1116", "line": "", "item": "Foreign tax",
        "original_amount": "110000", "exchange_rate": "11.00",
        "rate_convention": "usd_per_unit",  # inverted on purpose
        "reconstructed_usd": "10000", "filed_usd": "10000"}])
    assert stats["conversion_mismatch"] == 1
    assert any("conversion check failed" in line for line in lines)


def test_unknown_rate_convention_is_malformed():
    lines, stats = run([{
        "form": "1116", "line": "", "item": "Foreign tax",
        "original_amount": "100", "exchange_rate": "11",
        "rate_convention": "sek_per_dollar-ish",
        "reconstructed_usd": "9", "filed_usd": "9"}])
    assert stats["malformed"] == 1


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
