# US Expat Tax - Ireland Overlay

Note: This Ireland overlay is a first draft and requires review by a qualified Irish and US tax adviser before reliance.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Ireland documents and questions. It does not replace the core workflow.
- Verify Irish rules with Revenue (Office of the Revenue Commissioners) and US treaty positions with the IRS treaty text, protocol and technical explanation for the tax year.
- Keep Irish Personal Public Service Numbers (PPSN), full bank account numbers or IBANs, and Revenue myAccount, ROS or MyGovID credentials out of chat, memory and skill files.
- Record whether the user is tax resident, ordinarily resident and domiciled in Ireland, and tax resident in the United States under domestic law. Apply the treaty only to the questions it actually answers.
- Agree explicit scope of assistance per jurisdiction (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any return. The taxpayer reviews, signs and submits every return.

## Collect the Irish evidence

- Collect the Irish income tax return (Form 11 for self-assessed taxpayers or Form 12 / myAccount Income Tax Return for PAYE taxpayers), Capital Gains Tax return (Form CG1, if separate), Notice of Assessment or Statement of Liability, Tax Credit Certificate and Preliminary Tax or ROS payment records. Keep the Revenue form labels in the file index so the user can find each document again.
- Collect the Employment Detail Summary (EDS), payslips, Benefit-in-Kind (BIK) statements, any Special Assignee Relief Programme (SARP) or Foreign Earnings Deduction (FED) records, and payroll summaries showing Income Tax, Universal Social Charge (USC) and Pay Related Social Insurance (PRSI). Reconcile gross pay, taxable benefits, pension contributions and net deposits.
- Collect bank, Credit Union, An Post State Savings and brokerage annual statements for every account. Record interest, Deposit Interest Retention Tax (DIRT), dividends, Dividend Withholding Tax (DWT), sales, fees, foreign withholding and the maximum balance during the year.
- Collect pension statements by type. Separate the Irish State Pension, occupational pension schemes, Personal Retirement Savings Accounts (PRSA), Retirement Annuity Contracts (RAC), Buy-Out Bonds or Personal Retirement Bonds (PRB), Approved Retirement Funds (ARF) and any US retirement account before deciding treatment.
- Collect housing and property records when a home, rental property, mortgage interest, Local Property Tax (LPT), Stamp Duty or a sale is involved. Irish and US character, depreciation and timing can differ.
- Use [the Ireland document list](templates/ireland-documents.md) and mark each item received, missing or not applicable.

## Map Irish amounts to US concepts

- Translate or map each Revenue label and then classify the item under US rules. An Irish tax-free or DIRT-exempt item (such as An Post State Savings interest or Prize Bond winnings) or non-remitted foreign income can still be US taxable income.
- Separate Irish Income Tax, CGT, DIRT and non-refundable DWT from USC, PRSI, Local Property Tax (LPT), Stamp Duty, Capital Acquisitions Tax (CAT), late-filing surcharges, interest and penalties. PRSI, LPT, Stamp Duty and CAT are not creditable income taxes on Form 1116. USC is generally claimed as a creditable income tax in practice, but there is no definitive published IRS guidance on it, so document the position and escalate if material.
- Check Ireland's calendar tax year (1 January to 31 December) and filing/payment timing: Pay and File for Income Tax is generally due by 31 October following the tax year (with an annual ROS online extension typically into mid-November; verify current-year rules), while CGT payment is split between 15 December of the tax year (January to November gains) and 31 January of the following year (December gains; verify current-year rules). Check cash versus accrual Form 1116 timing, withheld amounts, preliminary tax, balancing payments and later refunds.
- Convert salary, investment income and Irish tax with the rate required for that item. Keep EUR amounts visible so the user can trace every converted figure.
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to Ireland from residence alone. Note that Irish SARP relief reduces Irish tax paid and lowers available foreign tax credit.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check benefits, employer pension contributions and equity awards (including Irish payroll withholding on share options; verify current-year rules) for different timing in Ireland and the United States.

## Handle Irish account wrappers and remittance rules carefully

- Identify ordinary bank and brokerage accounts, Credit Union accounts, An Post State Savings (including Prize Bonds), Irish or EU UCITS ETFs and mutual funds, unit-linked life assurance investment bonds and pension wrappers separately. Irish tax-free or gross roll-up treatment does not remove US tax.
- Treat An Post State Savings and Prize Bonds as US taxable income (interest or winnings) with no Irish tax to credit, even though they are exempt from DIRT in Ireland.
- Treat Irish-domiciled or EU UCITS ETFs and mutual funds as a PFIC (Form 8621) escalation check. Ireland also applies an 8-year deemed disposal exit tax regime to Irish/EU investment funds and certain offshore funds (verify current-year rate and rules), which can create severe timing mismatches with US realization and foreign tax credit rules. Escalate before filing.
- Treat Irish unit-linked life assurance investment bonds as an escalation item: they rarely qualify as life insurance under IRC 7702 (risking annual ordinary income under IRC 7702(g)), a 1 percent foreign insurance excise tax (Form 720, IRC 4371) can apply unless treaty-exempted, underlying non-US funds require PFIC analysis, and Ireland's 8-year deemed disposal exit tax can misalign with US tax years.
- Check domicile and the Irish remittance basis carefully. A non-domiciled US citizen resident in Ireland is generally not taxed by Ireland on unremitted foreign-source income and gains (subject to Irish statutory exceptions; verify current-year rules). Unremitted foreign gains bear zero Irish tax, fail the IRC 865(g)(2) 10 percent test and are US-source; later remittances can trigger Irish tax years after the US return was filed, creating credit timing mismatches.
- Ordinary Irish CGT disposals taxed at Ireland's standard CGT rate (verify current-year rate) normally pass the IRC 865(g)(2) 10 percent test, but test per sale because Ireland's annual CGT exemption, losses, non-remittance or EUR/USD basis swings can drop the Irish tax below 10 percent of the US gain.
- Record acquisition dates, cost basis in EUR and USD, reinvested distributions and sales. Reconcile Irish CGT computations and any US Form 1099-B to US Form 8949 and Schedule D. High Irish tax does not by itself eliminate US tax because the passive-category foreign tax credit limit and the 3.8 percent NIIT (which statutory foreign tax credits do not offset) apply separately.
- Include accounts for FBAR and Form 8938 analysis even when Ireland exempts the income or does not tax unremitted funds.

## Apply the treaty with care

- Start from the saving clause (Article 1 of the US-Ireland tax treaty; verify current treaty text and protocol). A US citizen usually remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and specific treaty exceptions.
- Check the treaty Limitation of Relief rule for remittance-basis taxpayers (Article 24(6); verify current treaty text): treaty relief generally applies only to the extent the income or gains are actually remitted to or received in Ireland, which can also affect the social security rule below. Verify the exact provision before claiming treaty relief on unremitted income.
- Check treaty resourcing (Article 24, Relief from Double Taxation; verify current treaty text) for US-source income taxed by Ireland. This can matter for dividends, interest, pensions, equity compensation and gains.
- Classify pensions and social security benefits before applying the treaty. Under the US-Ireland treaty (verify exact subparagraphs in the current treaty text), Article 18(1)(b) makes social security payments by one state to a resident of the other state taxable only in the residence state, and Article 1(5)(a) carves that rule out of the saving clause -- so US Social Security paid to an Irish treaty resident is generally taxable only in Ireland, not in the paying state. That cross-border rule does not by itself exempt an Irish State Pension paid to an Irish resident from US tax for a US citizen, and private and occupational pensions (Article 18(1)(a)) remain subject to the saving clause. Government service pensions are addressed separately (Article 19).
- Escalate Irish occupational pensions, PRSAs, RACs, Buy-Out Bonds (PRBs) and Approved Retirement Funds (ARFs): verify current treaty text and IRS guidance before assuming US tax deferral, because employer contributions to non-qualified plans can be currently taxable under IRC 402(b), and trust-based or self-directed wrappers can trigger Form 3520 or 3520-A foreign trust reporting and PFIC analysis depending on plan structure.
- For self-employment in Ireland, check the US-Ireland Social Security (Totalization) Agreement: US self-employment tax (Schedule SE) applies alongside Irish Class S PRSI unless a Certificate of Coverage is obtained from the Irish Department of Social Protection (DSP). Irish PRSI is never creditable on Form 1116.
- Check dividend (Article 10) and interest (Article 11) withholding under domestic law and the treaty (verify current treaty text). Reconcile DWT and US withholding claimed in each country; only non-refundable foreign tax is creditable.
- Record any treaty-based return position (including whether Form 8833 disclosure is required). Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map with Irish return treatment, US return treatment, source country, EUR/USD conversion and foreign tax credit category for each item.
- Explain income taxed in Ireland but excluded in the United States, income taxed in the United States but exempt or unremitted in Ireland (such as State Savings, Prize Bonds, unremitted non-dom investment income or IRC 988 currency gains) and income taxed in both.
- Reconcile the Irish Notice of Assessment or Statement of Liability and CGT payment records to the Form 1116 claim. Explain PRSI, USC analysis, LPT, Stamp Duty, refunds, payment timing and non-creditable items.
- Compare account lists across Irish statements, FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate a small US balance due through NIIT, sourcing (including IRC 865(g)(2)), credit limits, SARP relief, unremitted non-dom income, State Savings, PRSI or USC exclusions, payment timing (such as December CGT paid in January), equity workdays and currency effects before calling it an error.
- Read [the Ireland issue guide](references/ireland-us-issues.md) before the dry run comparison.

## Document access

- Work from Irish documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of PPSN, IBANs, full account numbers and other identifiers not needed for the arithmetic.
- Do not ingest unredacted Form 11, Notice of Assessment, Statement of Liability or Employment Detail Summary PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [Revenue (Office of the Revenue Commissioners)](https://www.revenue.ie) for Irish Income Tax (Form 11 and Form 12), CGT, DIRT, DWT, USC, SARP, remittance basis, exit tax and current-year Pay and File deadlines.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing and foreign tax credit rules.
- [IRS Ireland tax treaty documents](https://www.irs.gov/businesses/international-businesses/ireland-tax-treaty-documents) for the US-Ireland treaty, protocol and technical explanation. Verify the current document before citing an article.
- Department of Social Protection (DSP) for Irish PRSI rules, State Pension statements and Certificates of Coverage under the US-Ireland Social Security Agreement (verify current application details on the official Irish government website).

## Alternatives for better results

- Consult a qualified Irish tax adviser for Irish treatment (especially remittance basis, SARP, ordinary residence and 8-year deemed disposal) and a US expat tax professional for US treatment when the same item falls between the systems. Give both the same income map.
- Keep Irish filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to learn which Irish documents actually drive the US return. Collect only those documents early in later years, while keeping the full account inventory.
