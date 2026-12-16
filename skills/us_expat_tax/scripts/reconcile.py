#!/usr/bin/env python3
"""Summarise differences in a tax dry-run reconciliation CSV.

Expected columns include reconstructed_usd and filed_usd. Blank amounts are
missing, not zero: a row blank on both sides is an unused template row, while
a row blank on one side only is an omission and is always reported. When
original_amount, exchange_rate and rate_convention are present, the converted
amount is checked against reconstructed_usd. Malformed cells are reported
with their row number instead of aborting the run. The script only reports
arithmetic differences; it does not decide which amount is legally correct.
"""

from __future__ import annotations

import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path


def parse_amount(value: str | None) -> Decimal | None:
    if value is None:
        return None
    text = value.strip().replace(",", "").replace("$", "")
    if not text:
        return None
    if text.startswith("(") and text.endswith(")"):
        text = "-" + text[1:-1]
    try:
        return Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"Invalid amount: {value!r}") from exc


def converted_usd(row: dict) -> Decimal | None:
    """Convert original_amount using exchange_rate and rate_convention.

    rate_convention is units_per_usd (foreign units per 1 USD, divide) or
    usd_per_unit (USD per 1 foreign unit, multiply). Returns None when the
    inputs are incomplete; raises ValueError on malformed or unknown values.
    """
    original = parse_amount(row.get("original_amount"))
    rate = parse_amount(row.get("exchange_rate"))
    convention = (row.get("rate_convention") or "").strip()
    if original is None or rate is None or not convention:
        return None
    if rate == 0:
        raise ValueError("exchange_rate is zero")
    if convention == "units_per_usd":
        return original / rate
    if convention == "usd_per_unit":
        return original * rate
    raise ValueError(f"Unknown rate_convention: {convention!r}")


def row_label(row: dict) -> str:
    return " ".join(
        part
        for part in [
            (row.get("form") or "").strip(),
            (row.get("line") or "").strip(),
            (row.get("item") or "").strip(),
        ]
        if part
    ) or "Unlabelled row"


def reconcile(rows: list[dict], threshold: Decimal) -> tuple[list[str], dict]:
    lines: list[str] = []
    stats = {"compared": 0, "shown": 0, "both_blank": 0, "one_sided": 0,
             "malformed": 0, "conversion_mismatch": 0}
    for index, row in enumerate(rows, start=2):  # row 1 is the header
        label = row_label(row)
        try:
            reconstructed = parse_amount(row.get("reconstructed_usd"))
            filed = parse_amount(row.get("filed_usd"))
            converted = converted_usd(row)
        except ValueError as exc:
            stats["malformed"] += 1
            lines.append(f"Row {index} ({label}): malformed cell, {exc}")
            continue
        if (converted is not None and reconstructed is not None
                and abs(converted - reconstructed) >= threshold):
            stats["conversion_mismatch"] += 1
            lines.append(
                f"{label}: conversion check failed, original amount converts "
                f"to {converted:,.2f} but reconstructed_usd is "
                f"{reconstructed:,.2f} [exchange rate]"
            )
        if reconstructed is None and filed is None:
            stats["both_blank"] += 1
            continue
        if filed is None:
            stats["one_sided"] += 1
            if abs(reconstructed) >= threshold:
                stats["shown"] += 1
                lines.append(
                    f"{label}: ONLY IN RECONSTRUCTED {reconstructed:,.2f}, "
                    f"missing from filed return [omission]"
                )
            continue
        if reconstructed is None:
            stats["one_sided"] += 1
            if abs(filed) >= threshold:
                stats["shown"] += 1
                lines.append(
                    f"{label}: ONLY IN FILED {filed:,.2f}, "
                    f"missing from reconstruction [omission]"
                )
            continue
        stats["compared"] += 1
        difference = reconstructed - filed
        if abs(difference) >= threshold:
            stats["shown"] += 1
            category = (row.get("category") or "").strip() or "unclassified"
            lines.append(
                f"{label}: reconstructed {reconstructed:,.2f}, "
                f"filed {filed:,.2f}, difference {difference:+,.2f} "
                f"[{category}]"
            )
    return lines, stats


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument(
        "--threshold",
        type=Decimal,
        default=Decimal("1"),
        help="Only show absolute differences at or above this USD amount",
    )
    args = parser.parse_args()

    with args.csv_file.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))

    lines, stats = reconcile(rows, args.threshold)
    for line in lines:
        print(line)
    print(
        f"Rows compared: {stats['compared']}; differences shown: "
        f"{stats['shown']}; one-sided omissions: {stats['one_sided']}; "
        f"unused template rows: {stats['both_blank']}; "
        f"malformed rows: {stats['malformed']}; "
        f"conversion mismatches: {stats['conversion_mismatch']}"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except OSError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2)
