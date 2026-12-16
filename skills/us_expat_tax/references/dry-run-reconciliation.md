# Dry Run Reconciliation Guide

Purpose: compare an independently reconstructed return with a return prepared by software or a professional, and explain every material difference.

## Method

1. Freeze the source document set. Record file names, tax year and the date received. Redact identifiers that are not needed for arithmetic.
2. Build the evidence ledger from source documents. Do not copy amounts from the filed return into the ledger.
3. Draft the return and calculate tax, credits, payments and balance due or refund.
4. Open the filed return and enter its line amounts in the reconciliation template. Template line labels follow Form 1040 as of tax year 2025; verify line numbers for the tax year. Record `rate_convention` (`units_per_usd` divides, `usd_per_unit` multiplies) and `rate_type` (`spot_payment`, `spot_trade`, `annual_avg`, `treasury_dec31`) for every converted amount, and let the reconciliation script check the conversion.
5. Compare at three levels: source amount, form placement and final tax effect. A line can match while the underlying classification is wrong, and a line can differ with no tax effect.
6. Explain the balance due or refund as a bridge: total tax, minus credits that reduce tax, minus withholding and payments, plus penalties and interest.
7. Classify differences and decide whether each one is understood, immaterial, a possible amendment issue or a professional review question.

## Difference categories

- Source data: a document was missing, duplicated, estimated or read incorrectly.
- Exchange rate: the wrong rate type, date or source was used.
- Sourcing: income was assigned to the wrong country, often because of workdays.
- Character: wages, pension, dividend, interest, gain or business income was classified differently.
- Timing: income or tax belonged to a different year under cash or accrual treatment.
- Creditability: a foreign levy was treated as creditable or noncreditable.
- Credit limit: the foreign tax credit was limited by category, excluded income or US source income.
- Form placement: the amount was reported on a different form or line with the same or different tax effect.
- Arithmetic: a subtotal, carryover or payment was added incorrectly.
- Unexplained: the filed return does not show why the amount was chosen. Ask for workpapers before concluding it is wrong.

## Why a small balance due can be correct

High foreign tax does not guarantee zero US tax. Investigate these causes first:

- US source wages, equity compensation, dividends, interest or gains that residence-country tax cannot fully offset, subject to treaty resourcing.
- Investment income taxed lightly, standard taxed or not taxed in the residence country but taxed in the United States.
- Foreign levies that are not creditable income taxes, including some social charges and yield or wealth based taxes.
- Foreign tax credit limits by income category and reductions for excluded income.
- Timing differences between foreign assessment or payment and the US credit year, including paid versus accrued credit treatment.
- Currency movement between earning income, paying foreign tax and converting amounts for the US return.
- US tax that foreign tax credits cannot offset, or a state tax balance separate from the federal return.
- Withholding or estimated payments that were slightly too low, plus interest or an underpayment amount.

## Output

Report four things:

1. The reconstructed balance due or refund and the filed amount.
2. A bridge explaining the difference in dollars.
3. The evidence and authority for each material position.
4. A clear recommendation: no action, ask the preparer for workpapers, seek professional review, or consider an amended return.

Do not recommend amending solely because two calculations differ. First establish which treatment the law and documents support, the amount at stake, interest and penalties, and whether the amendment window is open.
