# US Expat Tax - Germany Overlay

**Draft status:** This overlay is a first draft and requires review by a qualified German tax adviser (Steuerberater) and a US international tax professional before reliance. Verify current-year rules, thresholds and treaty provisions before filing.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Germany documents and questions. It does not replace the core workflow.
- The taxpayer always reviews, signs and submits every return and payment. Agree explicit scope of assistance per jurisdiction (`prepare_here`, `handle_externally`, or `out_of_scope`) before preparing, filing or paying any federal, state or German return.
- Verify German rules with the local Finanzamt, Bundeszentralamt für Steuern (BZSt) or a qualified Steuerberater, and verify US treaty positions with the IRS treaty text, protocol and technical explanation for the tax year.
- Keep German tax IDs (Steueridentifikationsnummer / Steuer-ID, Steuernummer), Sozialversicherungsnummer, full IBANs and ELSTER credentials out of chat, memory and skill files.
- Record whether the user is tax resident in Germany (unbeschränkte Steuerpflicht via Wohnsitz or habitual abode), tax resident in the United States or both under domestic law. Apply the treaty only to the questions it actually answers.

## Collect the German evidence

- Collect the German income tax return (Einkommensteuererklärung with all Anlagen), the tax assessment notice (Einkommensteuerbescheid), quarterly prepayment notices (Vorauszahlungsbescheide) and payment records. Keep German document names in the file index so the user can trace every figure.
- Collect employer year-end wage tax certificates (Ausdruck der elektronischen Lohnsteuerbescheinigung), December payslips, benefit statements and equity award records. Reconcile gross wages, tax-free allowances, pension deductions and Lohnsteuer withheld.
- Collect bank and brokerage annual tax certificates (Jahressteuerbescheinigung), detailed earnings statements (Erträgnisaufstellung) and year-end custody statements (Depotauszug) for every account. Record interest, dividends, sales, Vorabpauschale, fees, foreign withholding and the maximum balance during the year.
- Collect pension statements by legal vehicle. Separate statutory pension (Deutsche Rentenversicherung), occupational pensions (betriebliche Altersvorsorge / bAV by specific vehicle), private pensions (Riester-Rente, Rürup-Rente, private Rentenversicherung) and any US retirement accounts before deciding US treatment.
- Collect housing and business records when a German home, rental property, EUR mortgage, sole proprietorship (Freiberufler / Gewerbetreibende) or GmbH/UG is involved.
- Use [the Germany document list](templates/germany-documents.md) and mark each item received, missing or not applicable.

## Map German amounts to US concepts

- Translate the German label and then classify the item under US rules. Income that is exempt or subject to progression (Progressionsvorbehalt) in Germany, such as Elterngeld, Kurzarbeitergeld, tax-free shift allowances or private capital gains after German holding periods, can still be US taxable income.
- Separate creditable German income taxes (Einkommensteuer, Lohnsteuer reconciled to the Bescheid, Kapitalertragsteuer / Abgeltungsteuer and Solidaritätszuschlag on creditable income tax) from social security contributions, Grundsteuer, Rundfunkbeitrag, interest and late penalties, and keep Kirchensteuer (church tax) separate: its creditability is disputed, with no clear IRS guidance, so do not claim or discard it without specialist authority. Test each amount for foreign tax credit eligibility.
- Check whether German tax was withheld, prepaid, assessed on a final or provisional Einkommensteuerbescheid, or refunded. Match the cash-basis or accrual-basis Form 1116 election to actual payment and assessment dates, and monitor for IRC 905(c) redeterminations when a later Bescheid adjusts the balance.
- Convert wages, investment items and German taxes using the exchange rate required for each item. Keep EUR amounts visible alongside USD figures so the user can trace every conversion.
- Compare FEIE (Form 2555) and FTC (Form 1116) carefully. Because German progressive income tax rates often exceed US federal rates on earned income, FTC frequently produces a better result, while remembering that foreign tax credits do not offset the 3.8 percent Net Investment Income Tax (NIIT, Form 8960).
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to Germany from residence alone. Escalate German startup equity deferral regimes that create timing mismatches with US vesting or exercise taxation.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.

## Handle German account wrappers carefully

- Identify ordinary brokerage accounts, ETF-Sparpläne, Bausparverträge, Kapitallebensversicherung, Fondsgebundene Lebensversicherung, Riester-Rente and Rürup-Rente separately. Local tax relief or deferral does not remove US reporting or US tax.
- Ask where every mutual fund or ETF is domiciled. Non-US funds, including EU-domiciled UCITS ETFs commonly bought through German brokers due to EU retail investor rules, are generally PFICs requiring Form 8621 analysis. Escalate PFIC holdings early.
- Do not assume Germany's annual Vorabpauschale (advance lump-sum tax on accumulating investment funds) aligns with US income realization or produces an automatically creditable foreign tax credit. Analyse the underlying US income, PFIC regime and credit timing separately.
- Remember that Germany's Sparer-Pauschbetrag (annual capital income allowance; verify current-year amount), loss-offset buckets (Verlustverrechnungstöpfe), pre-2009 grandfathered exemptions and holding-period exemptions for private real estate or certain private assets do not shield US tax.
- Test each share or personal-property sale against the IRC 865(g)(2) 10 percent foreign tax test. Normal sales taxed at Germany's 25 percent Abgeltungsteuer plus Solidaritätszuschlag typically pass, making the gain foreign-source; sales shielded by the Sparer-Pauschbetrag, German loss offsets, holding-period exemptions or FX basis differences can fall below 10 percent and become US-source unless treaty resourcing applies.
- Treat Kapitallebensversicherung, Fondsgebundene Lebensversicherung, Riester-Rente and Rürup-Rente as escalation items. Policies may fail IRC 7702 life insurance rules (taxing annual buildup under IRC 7702(g)), trigger the 1 percent foreign insurance excise tax on Form 720 (IRC 4371) unless treaty-exempted, create Form 3520 / 3520-A foreign trust reporting, or hold underlying PFICs.
- Include German accounts, cash-value insurance policies and qualifying individual pension accounts in FBAR and Form 8938 analysis even when Germany does not tax the account currently.

## Apply the treaty with care

- Start from the saving clause (Article 1(4) of the US-Germany treaty). A US citizen generally remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and narrow saving-clause exceptions in Article 1(5). Verify the current treaty text and 2006 Protocol before citing any article.
- Check treaty resourcing under Article 23 for US-source income taxed by Germany, such as US dividends or gains, after applying treaty withholding limits (generally Article 10 for dividends and Article 11 for interest; verify current rates and exceptions).
- Classify employment income under Article 15 when short-term US or cross-border workdays occur, and verify government service pensions and pay under Article 19.
- Classify pensions and social security benefits before applying Article 18 and Article 18A. Under the US-Germany treaty as amended, social security benefits (Article 18(5)) are carved out of the saving clause and taxable only in the country of residence, private pensions are generally subject to the saving clause, Article 18A(1) (carved out) generally defers tax on income earned inside a qualifying pension plan in the other state until distribution, and Article 18A(5) (also carved out) can let a US citizen resident in Germany and employed by a German employer exclude or deduct contributions to a German employer pension plan, limited to German relief and to what a generally corresponding US plan would allow and subject to competent-authority correspondence. Verify exact treaty text and escalate material positions.
- Flag German taxation of US retirement distributions: from 2025, distributions from US plans funded with tax-favoured contributions (such as a traditional 401(k); traditional IRA classification is less settled) are generally fully taxable in Germany under section 22 no. 5 EStG as amended, and Germany taxes the earnings portion of a Roth distribution even though it is US tax-free, so no US credit may be available against that German tax. Verify current-year German law before withdrawing or converting.
- Escalate German occupational pensions (bAV), as US treatment differs across Germany's five legal vehicles (Direktzusage, Unterstützungskasse, Direktversicherung, Pensionskasse, Pensionsfonds) and can involve IRC 402(b), Form 3520 / 3520-A or Article 18A analysis.
- For self-employment in Germany (Freiberufler / Gewerbetreibende), check the US-Germany Totalization Agreement: US self-employment tax (Schedule SE) applies unless exempt under the agreement and documented with a Certificate of Coverage (for German coverage, requested from the local Krankenkasse that collects the contributions, form D/USA 101 for employees; an EU Entsendebescheinigung / A1 is a different document). Escalate when a German self-employed person is not mandatorily covered by statutory German pension insurance. German social security contributions are never creditable on Form 1116.
- Escalate German exit tax (Wegzugsbesteuerung) before any move out of Germany by a long-term German resident holding 1 percent or more of any corporation (German or US) or, from 2025, investment fund units meeting the statutory thresholds (broadly 1 percent of a fund or EUR 500,000 acquisition cost in one fund; verify current-year rules), and escalate ownership of a German GmbH/UG (Form 5471 / CFC; a GmbH is a per se corporation for US purposes, so no check-the-box election is available) or a US LLC (German hybrid entity risk).
- Record any treaty-based return position and check whether Form 8833 disclosure is required. Escalate material or uncertain treaty claims.

## Reconcile the two returns

- Build one income map showing German return treatment, US return treatment, source country, currency conversion and Form 1116 category for each item.
- If the taxpayer files jointly in Germany (Zusammenveranlagung) with a nonresident alien spouse, allocate only the US taxpayer's legal-liability share of German tax to Form 1116, and compare US Married Filing Separately, Head of Household and IRC 6013(g) carefully before making any election.
- Reconcile German final tax on the Einkommensteuerbescheid to the foreign tax credit claim. Explain refunds, Kirchensteuer, social contributions, Vorabpauschale mismatches, interest and penalties that are excluded.
- Compare account inventories across German statements, FBAR and Form 8938. Explain accounts that appear on one form but not another.
- Investigate a small US balance due through sourcing, NIIT, credit limits, non-creditable levies, exempt German gains, fund income, US workdays, timing and currency effects (including IRC 988 on a EUR mortgage) before calling it an error.
- Read [the Germany issue guide](references/germany-us-issues.md) before the dry run comparison.

## Document access

- Work from German documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of Steuer-ID, Steuernummer, Sozialversicherungsnummer, IBANs and other identifiers not needed for the arithmetic.
- Do not ingest unredacted Einkommensteuerbescheid, Einkommensteuererklärung, Lohnsteuerbescheinigung or Jahressteuerbescheinigung PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [IRS Germany tax treaty documents](https://www.irs.gov/businesses/international-businesses/germany-tax-treaty-documents) for the US-Germany income tax treaty, 2006 Protocol and technical explanation. Verify the current document before citing an article.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing and Form 1116 coordination.
- [Bundeszentralamt für Steuern (BZSt)](https://www.bzst.de) for German federal cross-border tax and Steuer-ID guidance. Verify current-year German rules in German when English summaries are incomplete.
- [ELSTER](https://www.elster.de) for German electronic tax return filing and official Einkommensteuererklärung forms.
- Social Security Administration (SSA) US-Germany Totalization Agreement guidance and Deutsche Rentenversicherung / DVKA guidance for Certificates of Coverage (verify current agency pages).

## Alternatives for better results

- Engage a German Steuerberater for the German filing and a US expat tax professional for the US filing when items straddle both systems (such as bAV, Riester/Rürup, PFICs, a GmbH/UG, a US LLC or Wegzugsbesteuerung). Give both advisers the same income map.
- Keep German filing and US filing as separate submissions built from one shared evidence ledger rather than forcing one return to copy the other.
- Use the first-year dry run to identify which German documents drive the US return so they can be collected early in later years while maintaining a complete account inventory.
