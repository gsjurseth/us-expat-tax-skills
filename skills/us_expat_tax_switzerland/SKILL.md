# US Expat Tax - Switzerland Overlay

**Draft status:** First draft for review. Have a qualified Swiss and US cross-border tax adviser verify canton-specific rules, treaty positions and current-year thresholds before relying on this overlay.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Switzerland documents and questions. It does not replace the core workflow.
- The taxpayer reviews, signs and submits every return and payment. Confirm explicit opt-in and scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) for each jurisdiction before filing or paying.
- Verify Swiss federal rules with the Swiss Federal Tax Administration (Eidgenössische Steuerverwaltung, ESTV / Administration fédérale des contributions, AFC), cantonal and municipal rules with the relevant cantonal tax office, and US treaty positions with the IRS treaty text, protocol and technical explanation for the tax year.
- Keep Swiss social insurance numbers (AHV/AVS numbers), full IBANs, tax portal logins and banking credentials out of chat, memory and skill files.
- Record whether the user is tax resident in Switzerland, tax resident in the United States or both under domestic law, and note the Swiss canton and municipality of residence. Then apply the treaty only to the questions it actually answers.

## Collect the Swiss evidence

- Collect the Swiss income and wealth tax return (Steuererklärung / Déclaration d'impôt), final tax assessment (Veranlagungsverfügung / Décision de taxation), provisional and final tax bills (Provisorische Rechnung / Schlussrechnung) and any tax-at-source statements (Quellensteuer / Impôt à la source) or subsequent ordinary assessment requests (Nachträgliche ordentliche Veranlagung). Use the local-language names in the file index so the user can find each document again.
- Collect the employer year-end salary certificate (Lohnausweis / Certificat de salaire), payslips, benefit statements and equity award schedules. Reconcile gross pay, taxable benefits, employee and employer pension deductions, tax withheld at source and net deposits.
- Collect bank and brokerage annual tax statements (Steuerauszug / Relevé fiscal) for every account. Record interest, dividends, sales, fees, Swiss 35 percent withholding tax (Verrechnungssteuer / Impôt anticipé), foreign withholding and the maximum balance during the year.
- Collect pension statements by pillar. Separate Pillar 1 social security (AHV/IV/EO / AVS/AI/APG), Pillar 2 occupational pensions (BVG/LPP, including any extra-mandatory plan and vested benefits account / Freizügigkeitskonto), Pillar 3a tied private pension accounts, Pillar 3b policies and any US retirement account before deciding treatment.
- Collect housing records when a Swiss home, rental property, mortgage interest, imputed rental value (Eigenmietwert / Valeur locative) or a property sale is involved. Swiss and US character, deductions and timing can differ.
- Use [the Switzerland document list](templates/switzerland-documents.md) and mark each item received, missing or not applicable.

## Map Swiss amounts to US concepts

- Translate the document label and then classify the item under US rules. A Swiss tax-free, tax-deductible or wealth-taxed item can still be taxable US income.
- Separate Swiss federal, cantonal and municipal income tax from cantonal/municipal wealth tax (Vermögenssteuer / Impôt sur la fortune), church tax (Kirchensteuer / Impôt ecclésiastique), social security contributions (AHV/IV/EO/ALV), media fees, military or fire-service levies, interest, penalties and refundable excess Swiss withholding tax (Verrechnungssteuer). Test each component for Form 1116 creditability.
- Check whether Swiss tax was withheld via Quellensteuer, paid on a provisional bill, finally assessed or refunded. Swiss final assessments often arrive one to two years after the tax year; align Form 1116 cash vs accrual elections carefully and track later adjustments for IRC 905(c) foreign tax redeterminations.
- Compare FEIE (Form 2555) and FTC (Form 1116) using the actual canton and municipality tax burden. Swiss effective income tax rates vary widely by canton; low-tax cantons often leave residual US tax if FTC alone is used, while higher-tax cantons can favour FTC on general-category wages. Remember that foreign tax credits do not offset the 3.8 percent Net Investment Income Tax (NIIT).
- Convert salary, investment income and Swiss tax with the exchange rate required for each item. Keep CHF amounts visible so the user can trace every converted figure.
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to Switzerland from residence alone.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check benefits, employer Pillar 2 contributions, equity awards and imputed rental value for different timing or inclusion rules in Switzerland and the United States.

## Handle Swiss account wrappers and pensions carefully

- Identify Pillar 3a accounts, Pillar 3b insurance policies, Pillar 2 pension and vested benefits accounts (Freizügigkeitskonto / Compte de libre passage) and ordinary brokerage accounts separately. Local Swiss tax deferral or exemption does not remove US tax.
- Private capital gains on securities are generally exempt from Swiss income tax for non-professional investors. Because no 10 percent foreign income tax is paid on the gain, the sale fails the IRC 865(g)(2) test and the gain is US-source for Form 1116 unless a treaty exception applies. Swiss wealth tax on the portfolio is not a creditable income tax.
- Do not deduct Pillar 3a contributions on the US return or treat Pillar 3a earnings as US tax-deferred. Interest, dividends and gains inside a Pillar 3a account are generally currently taxable in the United States, any underlying non-US funds require PFIC analysis (Form 8621), and depending on wrapper structure, foreign trust (Form 3520 / 3520-A) or foreign insurance rules may apply. Escalate Pillar 3a trust or insurance classification when material.
- Treat Pillar 3b savings or endowment insurance (Lebensversicherung / Assurance-vie) as an escalation item: it rarely qualifies as life insurance under IRC 7702, so annual contract growth can be ordinary income under IRC 7702(g), a 1 percent foreign insurance excise tax (Form 720, IRC 4371) can apply unless treaty-exempted, and underlying non-US funds need PFIC analysis.
- Escalate Pillar 2 (BVG/LPP) plans and vested benefits accounts: Swiss occupational pensions are not US-qualified under IRC 401(a), and the US-Switzerland treaty has no general US deferral rule for ongoing employee or employer contributions. Employer contributions and vested accrued growth can be currently taxable under IRC 402(b), and certain structures (including individual vested benefits accounts or plans where employee contributions exceed employer contributions) require Form 3520 / 3520-A review.
- Ask what each fund is, where it is domiciled and whether it is a US-domiciled fund. Treat Swiss-domiciled funds, UCITS ETFs and fund-based Pillar 3a products as a PFIC escalation check (Form 8621).
- Record acquisition dates, cost basis in CHF and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the CHF result looks flat.
- Reconcile Swiss brokerage statements (Steuerauszug) and any US Form 1099-B to US Form 8949 and Schedule D, and check NIIT separately.
- Include Swiss bank, brokerage, Pillar 3a, Pillar 3b cash-value and individual Pillar 2 / vested benefits accounts in the FBAR and Form 8938 inventory even when Switzerland defers or exempts the income.

## Apply the treaty with care

- Start from the saving clause in the US-Switzerland income tax treaty. A US citizen usually remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and specific treaty exceptions. Verify the current treaty text, 2009 Protocol and Technical Explanation before citing any article number.
- Check treaty resourcing for US-source income taxed by Switzerland. This can matter for dividends, interest, pensions and equity compensation, though resourcing does not create credits where Switzerland charges zero tax.
- Classify Pillar 1 social security (AHV/AVS), Pillar 2 occupational pensions, Pillar 3a/3b distributions and government service pensions before applying the treaty. Unlike the Nordic treaties, the US-Switzerland treaty does **not** carve social security out of the saving clause: Article 18(1) allocates private pensions to the residence state and Article 19(4) lets the residence state tax social security benefits with source-state tax capped at 15 percent, but a US citizen remains taxable by the United States under the saving clause, with relief through Article 23 credits/resourcing. Do not report AHV/AVS or US Social Security as taxable only in the paying state. Escalate material pension or lump-sum positions (verify treaty text and protocol).
- Escalate Swiss lump-sum taxation (Pauschalbesteuerung / Imposition d'après la dépense) immediately: treaty residence generally requires the 'modified' lump sum that includes Swiss tax on all US-source income in the base (Article 4(5); verify text), and whether expenditure-based tax is a creditable net income tax on Form 1116 is unsettled with no clear IRS authority — do not claim it routinely.
- For self-employment in Switzerland, check the US-Switzerland totalization agreement: US self-employment tax (Schedule SE) applies unless the taxpayer is covered by the Swiss system under the agreement and obtains a Certificate of Coverage from the Swiss compensation office. Swiss social security contributions (AHV/IV/EO/ALV) are never creditable on Form 1116.
- Check dividend and interest withholding under domestic law and the treaty. Switzerland withholds 35 percent Verrechnungssteuer domestically on Swiss dividends and certain interest; only the non-refundable treaty-rate tax (verify treaty text for current rates and pension-fund exemptions) can be considered for Form 1116, not refundable excess withholding.
- For US dividends held through a Swiss bank, collect the DA-1 (Swiss credit for non-refundable foreign withholding, generally only above CHF 100 in total, claim within three years) and any R-US 164 additional-retention reclaim. A US citizen gives the broker Form W-9, not W-8BEN, and cannot claim the 15 percent treaty rate as a non-US person would; reconcile Swiss DA-1 credit against the US return so the same US tax is not relieved twice (verify current ESTV forms and deadlines).
- Record any treaty-based return position and check whether Form 8833 disclosure is required. Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map with Swiss return treatment, US return treatment, source country, currency conversion and foreign tax credit category for each item.
- Explain income taxed in Switzerland but excluded or ignored in the United States (such as imputed rental value, where applicable), income taxed in the United States but exempt or deferred in Switzerland (such as private capital gains, Pillar 3a growth or employer Pillar 2 contributions) and income taxed in both.
- Reconcile Swiss provisional payments, Quellensteuer and final assessments to the Form 1116 claim. Explain wealth tax, church tax, social contributions, refunds, interest and other non-creditable levies.
- Compare account lists across the Swiss securities and wealth schedule (Wertschriftenverzeichnis / État des titres), FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate a small US balance due through canton tax rate differences, US-source capital gains under IRC 865(g)(2), NIIT, non-creditable wealth tax or social charges, Pillar 2/3a inclusions, US workdays, payment timing and currency effects before calling it an error.
- Read [the Switzerland issue guide](references/switzerland-us-issues.md) before the dry run comparison.

## Document access

- Work from Swiss documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of AHV/AVS numbers, IBANs and other identifiers not needed for the arithmetic.
- Do not ingest unredacted Steuererklärung, Veranlagungsverfügung, Lohnausweis or Steuerauszug PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [Swiss Federal Tax Administration (ESTV / AFC)](https://www.estv.admin.ch) for federal income tax, Verrechnungssteuer and general Swiss tax guidance. Check the relevant cantonal tax authority website for cantonal and municipal rates, deadlines and forms.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing and foreign tax credit rules.
- [IRS Switzerland tax treaty documents](https://www.irs.gov/businesses/international-businesses/switzerland-tax-treaty-documents) for the US-Switzerland treaty, 2009 Protocol and Technical Explanation. Verify the current document before citing an article.
- Social Security Administration (SSA) US-Switzerland International Social Security Agreement guidance (search SSA International Programs for Switzerland) for Certificate of Coverage and totalization rules.

## Alternatives for better results

- Ask a Swiss cantonal tax adviser for the Swiss treatment and a US expat tax professional for the US treatment when the same item falls between the systems (especially Pillar 2/3a, equity awards, lump-sum withdrawals or canton moves). Give both the same income map.
- Keep Swiss filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to learn which Swiss documents actually drive the US return. Collect those documents early in later years, while keeping the full account and pillar inventory.
