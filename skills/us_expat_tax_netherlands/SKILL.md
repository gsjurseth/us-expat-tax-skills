# US Expat Tax - Netherlands Overlay

> **Draft status:** This overlay is a first draft and must be reviewed by a qualified Netherlands-US cross-border tax adviser before reliance. Verify current-year rules with Belastingdienst and the IRS before filing.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Netherlands documents and questions. It does not replace the core workflow.
- The taxpayer must review, sign and submit every return. Agree explicit scope of assistance per jurisdiction (`prepare_here`, `handle_externally`, or `out_of_scope`) before preparing, filing or paying any US federal, US state or Dutch return.
- Verify Dutch rules with Belastingdienst (and social security rules with the Sociale Verzekeringsbank, SVB) and verify US treaty positions with the IRS treaty text, protocols and technical explanations for the tax year.
- Keep Dutch burgerservicenummers (BSN), full IBAN or account numbers, and DigiD credentials out of chat, memory and skill files.
- Record whether the user is tax resident in the Netherlands, tax resident in the United States or both under domestic law, including any migration-year split (`M-biljet`). Apply the treaty only to the questions it actually answers.

## Collect the Dutch evidence

- Collect the Dutch income tax return (`aangifte inkomstenbelasting` — `P-biljet`, `M-biljet` or `C-biljet`), provisional assessment (`voorlopige aanslag`), final assessment (`definitieve aanslag`) and any protective exit assessment (`conserverende aanslag`). Use the Dutch labels in the file index so the user can trace every document.
- Collect employer annual wage statements (`jaaropgaaf` or `jaaropgave`), December payslips (`loonstrook`), benefit summaries, equity records and any `30%-regeling` (30 percent ruling) decision letter. Reconcile gross pay, tax-free allowances, wage tax withheld (`loonheffing`) and net deposits.
- Collect bank and brokerage annual statements (`jaaroverzicht`) for every account. Record January 1 and December 31 balances, maximum balance during the year, interest, dividends, realized sales, fees and foreign withholding.
- Collect pension and annuity statements by type. Separate Dutch state pension (`AOW`), occupational pensions (`Uniform Pensioenoverzicht` / `UPO`, `pensioenfonds`, `PPI` or `pensioenverzekeraar`), private retirement accounts (`lijfrente` and `banksparen`) and any US retirement account before deciding treatment.
- Collect housing and business records when a home (`WOZ-beschikking`, mortgage `jaaroverzicht`, purchase/sale deeds), rental property, sole proprietorship (`eenmanszaak` / `ZZP`) or Dutch company (`BV`, Box 2 substantial shareholding) is involved.
- Use [the Netherlands document list](templates/netherlands-documents.md) and mark each item received, missing or not applicable.

## Map Dutch amounts to US concepts

- Translate the Dutch label and then classify the item under US rules. Income that is tax-free, allowance-exempt or notional-taxed in the Netherlands is often still taxable US income.
- Treat the tax-free allowance under the `30%-regeling` (expatregeling) as taxable US gross wages. Verify current-year cap, percentage and transitional rules: partial non-resident status (`partieel buitenlands belastingplichtig`) was abolished from 2025 (transitional use through the 2026 return only for rulings first applied by the end of 2023), the allowance is capped by reference to the WNT norm, and the maximum percentage falls to 27 percent from 2027 for rulings started in 2024 or later. Compare FEIE against the Foreign Tax Credit because the reduced Dutch tax base lowers the effective Dutch tax rate.
- Separate Dutch income tax (`inkomstenbelasting`) from national insurance contributions (`premie volksverzekeringen`), income-dependent healthcare contributions (`inkomensafhankelijke bijdrage Zorgverzekeringswet` / `bijdrage Zvw`), municipal levies (`OZB`, water board fees), interest (`belastingrente`) and penalties. Only net income tax after Dutch tax credits (`heffingskortingen`) is potentially creditable on Form 1116.
- Check whether Dutch tax was withheld (`loonheffing`), provisionally assessed (`voorlopige aanslag`), finally assessed (`definitieve aanslag`), refunded or deferred under a `conserverende aanslag`. Use payment or accrual rules consistently and watch for IRC 905(c) foreign tax redeterminations.
- Convert income and Dutch tax from EUR to USD with the exchange rate required for each item. Keep EUR amounts visible so the user can trace every converted figure.
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to the Netherlands from residence alone.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check employer pension contributions, `eigenwoningforfait` (imputed home rental value), mortgage interest (`hypotheekrenteaftrek`) and equity awards for different timing or character in the Netherlands and the United States.

## Handle Dutch accounts, Box 3 and wrappers carefully

- Separate Box 1 accounts (`lijfrente`, blocked `banksparen`), Box 2 substantial shareholdings (`aanmerkelijk belang`, generally 5 percent or more in a `BV`), Box 3 savings/investments and ordinary US accounts. Dutch Box classification does not control US income character.
- Do not assume Dutch Box 3 tax (`vermogensrendementsheffing` or transitional actual-return rules; verify current-year rules) creates an automatically creditable foreign income tax or replaces US tax on actual dividends, interest and realized capital gains. Since the Wet tegenbewijsregeling box 3 (in force 19 July 2025) a taxpayer may rebut the deemed return with a lower actual return, which for Dutch purposes includes unrealised value changes and is reported in the return from 2025 (Opgaaf werkelijk rendement for earlier years); that Dutch actual-return figure is not the US income figure. Analyse actual underlying income and the Box 3 levy separately, and escalate Box 3 creditability positions.
- A portfolio share sale in Box 3 generally bears no separate Dutch capital gains tax of at least 10 percent on the realized gain, so it fails the IRC 865(g)(2) 10 percent test and the gain is US-source unless treaty resourcing applies. Contrast with a Box 2 substantial shareholding sale taxed at 10 percent or more; verify per sale because currency or basis differences can change the ratio.
- Ask what each fund is, where it is domiciled and whether it is a US-domiciled fund. EU PRIIPs rules often lead Dutch banks and brokers to offer Dutch `beleggingsfondsen` or EU UCITS ETFs; treat non-US mutual funds and ETFs as a PFIC (Form 8621) escalation check.
- Treat `lijfrente`, `banksparen`, `kapitaalverzekering` and Dutch endowment/annuity insurance policies as escalation items: Dutch tax deferral or Box 3 exemption (such as green savings, `groen beleggen`) does not confer US tax deferral. Check underlying income, PFIC status, IRC 7702/72 rules, the 1 percent foreign insurance excise tax (Form 720, IRC 4371) unless treaty-exempted, and possible Form 3520 or 3520-A foreign trust reporting.
- Escalate any ownership in a Dutch `BV` or partnership (`VOF` / `CV`): check Form 5471 (CFC, Subpart F, GILTI), Form 8865 or Form 8858 alongside Dutch Box 2 and `conserverende aanslag` rules.
- Record acquisition dates, cost basis in EUR and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the EUR result looks flat.
- Reconcile Dutch brokerage sales and any US Form 1099-B to US Form 8949 and Schedule D. Note that foreign tax credits do not offset the 3.8 percent Net Investment Income Tax (NIIT, Form 8960); escalate any treaty-based NIIT question.
- Include Dutch bank, brokerage, `en/of` joint accounts, `banksparen`, `lijfrente` and individual-account pension plans in FBAR and Form 8938 analysis even when the Netherlands taxes them under Box 3 or exempts current income.

## Apply the treaty and totalization rules with care

- Start from the saving clause in the US-Netherlands income tax treaty (Article 24; verify exact article and paragraph numbers in the consolidated treaty text and 2004 protocol before citing). A US citizen generally remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and specific treaty exceptions.
- Check treaty resourcing under the relief-from-double-taxation article (Article 25; verify current treaty text) for US-source income taxed by the Netherlands. This can matter for US-source dividends, interest, pensions, equity compensation and certain gains.
- Classify pensions and social security benefits before applying the treaty (Article 19 for pensions/social security and Article 20 for government service; verify the current consolidated treaty text and 2004 protocol before citing). Social security and other public pensions (Article 19(4), such as Dutch `AOW` and US Social Security) are excepted from the saving clause and taxable only in the paying state, while periodic private and occupational pensions (Article 19(1), residence state) generally remain subject to the saving clause for a US citizen. Check Article 19(2) non-periodic or lump-sum pension payments where the recipient was resident in the other state within the preceding five years, and the Article 25 reverse-credit rule, before taking a lump sum.
- Escalate Dutch occupational pensions (`pensioenfonds`, `PPI` and `pensioenverzekeraar`), but do not assume there is no treaty relief: Article 19(7) (excepted from the saving clause) generally defers US tax on income earned inside a Dutch exempt pension trust until it is paid out, and Article 19(10) (also excepted) can let a US citizen resident in the Netherlands, employed in the Netherlands by a Dutch employer, deduct or exclude employee contributions and exclude employer contributions and accruals, limited to Dutch relief and to what a generally corresponding US employer plan would allow and subject to competent-authority correspondence. That relief does not reach individual `lijfrente` / `banksparen` products. Confirm exempt-pension-trust status, Form 8833 disclosure, IRC 402(b) exposure for amounts outside Article 19(10), and Form 3520 or 3520-A reporting or any Rev. Proc. 2020-17 exemption (including individual defined-contribution pots under Dutch pension reform; verify current-year rules).
- For self-employment in the Netherlands (`ZZP` / `eenmanszaak`), check the US-Netherlands Social Security Totalization Agreement: US self-employment tax (Schedule SE) applies on top of Dutch social contributions unless the taxpayer obtains a Certificate of Coverage from the Sociale Verzekeringsbank (SVB), and Dutch social charges (`premie volksverzekeringen` and `bijdrage Zvw`) are never creditable on Form 1116.
- Check dividend (Article 10) and interest (Article 11) withholding under domestic law and the treaty; verify current rates and exemptions in the treaty text and reconcile withholding claimed in each country.
- Record any treaty-based return position and check whether Form 8833 disclosure is required. Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map showing Dutch return treatment (Box 1, Box 2, Box 3 or exempt), US return treatment, source country, EUR-to-USD conversion and Form 1116 category for each item.
- Explain income taxed in the Netherlands but excluded in the United States, income taxed in the United States but exempt or notional-taxed in the Netherlands (such as the `30%-regeling` portion or Box 3 realized gains), and income taxed in both.
- Reconcile Dutch `definitieve aanslag` income tax to the US foreign tax credit claim. Explicitly strip out `premie volksverzekeringen`, `bijdrage Zvw`, `heffingskortingen` reductions, Box 3 levies not qualifying for credit, deferred `conserverende aanslag` balances, refunds, interest and penalties.
- Compare account inventories across Dutch Box 3 / bank statements, FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate an unexpected US balance due through sourcing, credit limits, the 30 percent ruling, non-creditable social premiums, Box 3 or PFIC income, NIIT, US workdays, timing and currency effects before calling it an error.
- Read [the Netherlands issue guide](references/netherlands-us-issues.md) before the dry run comparison.

## Document access

- Work from Dutch documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of BSN, full IBANs, DigiD details and other identifiers not needed for the arithmetic.
- Do not ingest unredacted `aangifte inkomstenbelasting`, `definitieve aanslag`, `jaaropgaaf` or `jaaroverzicht` PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [Belastingdienst](https://www.belastingdienst.nl) for Dutch income tax returns (`aangifte inkomstenbelasting`), Box 1/2/3 rules, `30%-regeling` guidance and `conserverende aanslag` rules. Verify current-year rules in Dutch when English summaries are incomplete.
- [Sociale Verzekeringsbank (SVB)](https://www.svb.nl) for `AOW` state pension information and Certificates of Coverage under the US-Netherlands Social Security Totalization Agreement.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for foreign tax credit and treaty resourcing guidance.
- [IRS Netherlands tax treaty documents](https://www.irs.gov/businesses/international-businesses/netherlands-tax-treaty-documents) for the US-Netherlands income tax treaty, protocols and technical explanations. Verify the current consolidated text before citing any article.

## Alternatives for better results

- Engage a qualified Dutch belastingadviseur for the Dutch return (especially for `M-biljet` migration years, `30%-regeling`, Box 3 rebuttal claims, `BV` ownership or `conserverende aanslag`) and a US expat tax professional for the US return. Give both the same income map.
- Keep Dutch filing and US filing as separate submissions built from one shared evidence ledger rather than forcing one return to mirror the other.
- Use a first-year dry run to identify which Dutch documents drive the US calculations, while keeping a complete annual account inventory for FBAR and Form 8938.
