# US Expat Tax - Portugal Overlay

> **Draft notice:** This Portugal overlay is a first draft and must be reviewed by a qualified Portugal and US tax adviser before reliance. Verify all current-year local rules, rates, thresholds and treaty provisions before preparing any return.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Portugal documents and questions. It does not replace the core workflow.
- The taxpayer reviews, signs and submits every return and payment. Confirm explicit opt-in and scope of assistance per jurisdiction before preparing, filing or paying any return.
- Verify Portuguese rules with the Autoridade Tributária e Aduaneira (AT) and US treaty positions with the IRS treaty text and protocol for the tax year.
- Keep Portuguese NIF (Número de Identificação Fiscal), NISS (Número de Identificação de Segurança Social), Cartão de Cidadão numbers, full bank account numbers and Portal das Finanças credentials out of chat, memory and skill files.
- Record whether the user is tax resident in Portugal (including whether under standard rules, legacy Residente Não Habitual (NHR/RNH) or IFICI), tax resident in the United States or both under domestic law. Then apply the treaty only to the questions it actually answers.

## Collect the Portugal evidence

- Collect the Portuguese income tax return (Declaração de IRS, Modelo 3, with all annexes such as Anexo A, B, E, F, G, H, J and L), the final tax assessment (Nota de Liquidação de IRS / Demonstração de Liquidação) and proof of tax payments or refunds. Keep Portuguese labels in the file index so the user can find each document again.
- Collect employer year-end income and withholding statements (Declaração de Rendimentos, Artigo 119.º do CIRS), monthly payslips (recibos de vencimento), benefit statements and equity records. For self-employment, collect recibos verdes (faturas-recibo), quarterly Segurança Social filings and payment receipts.
- Collect bank and brokerage annual tax statements (declaração anual de rendimentos, comprovativo de retenções na fonte and extratos bancários) for every account. Record interest, dividends, sales, fees, Portuguese withholding (retenção na fonte) and the maximum balance during the year.
- Collect pension statements by type. Separate Portuguese public pension (Segurança Social or Caixa Geral de Aposentações), employer occupational pensions (fundos de pensões), private Plano Poupança Reforma (PPR) accounts and any US retirement account before deciding treatment.
- Collect property and housing records when a home, rental property, mortgage interest, IMI, AIMI or a sale is involved. Portuguese and US character, reinvestment deferral and timing rules can differ.
- Use [the Portugal document list](templates/portugal-documents.md) and mark each item received, missing or not applicable.

## Map Portuguese amounts to US concepts

- Track the local tax calendar: Portugal uses a calendar tax year (1 January to 31 December), with Modelo 3 traditionally filed from 1 April to 30 June and final assessments typically issued by 31 July with payment due by 31 August (verify current-year rules). Check whether cash-basis or accrual-basis foreign tax credit timing applies when Year 1 balance due is paid in Year 2; the accrual election is irrevocable without IRS consent, not a year-by-year choice.
- Translate the document label and then classify the item under US rules. Income that is exempt or taxed at a flat rate (taxa liberatória) in Portugal, or exempt under NHR or IFICI, can still be fully taxable US income.
- Separate creditable Portuguese IRS income tax (including solidarity surcharge / taxa adicional de solidariedade where structured as an income surtax; verify current-year rules) from Segurança Social contributions, IMI (municipal property tax), AIMI (additional real estate surcharge), Imposto do Selo (stamp duty), interest and penalties. Test each amount for foreign tax credit eligibility.
- Check whether Portuguese tax was withheld, assessed, refunded or finally paid. Track later AT adjustments or refunds for IRC 905(c) foreign tax redeterminations.
- Convert income and Portuguese tax from EUR to USD with the rate required for that item. Keep EUR amounts visible so the user can trace every converted figure.
- Compare FEIE and FTC carefully. Progressive Portuguese IRS rates often favor FTC on regular earned income, while lower effective rates under NHR, IFICI or local exemptions can change the comparison. Remember that foreign tax credits under domestic law do not offset the 3.8 percent US Net Investment Income Tax (NIIT).
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to Portugal from residence alone.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check benefits, employer pension contributions and equity awards for different timing and character in Portugal and the United States.

## Handle Portuguese account wrappers carefully

- Identify PPRs (fundo PPR vs seguro PPR), seguros de capitalização (unit-linked or capitalisation life insurance wrappers), Certificados de Aforro, Certificados do Tesouro and ordinary brokerage accounts separately. Portuguese tax deferral or reduced local rates do not create US tax deferral or qualified retirement status.
- Treat seguro PPR and seguros de capitalização (unit-linked insurance wrappers) as escalation items: they rarely qualify as life insurance under IRC 7702, so annual inside buildup can be currently taxable ordinary income under IRC 7702(g), a 1 percent foreign insurance excise tax (Form 720, IRC 4371) can apply unless treaty-exempted, and underlying non-US funds require PFIC analysis.
- Treat fundo PPR, Portuguese mutual funds (fundos de investimento mobiliário / OIC) and European UCITS ETFs as PFIC (Form 8621) escalation checks. Ask what each fund is, where it is organised and whether it is a US-domiciled reporting fund. Also escalate whether a fundo PPR triggers Form 3520 or 3520-A foreign trust reporting.
- Check IRC 865(g)(2) per sale for capital gains: for a US citizen resident in Portugal, gain on personal property (such as stock) is US-source unless Portugal imposes an income tax of at least 10 percent on the gain. Gains exempt under NHR, IFICI or local rules (such as qualifying cryptoasset holdings; verify current-year rules) fail the 10 percent test and remain US-source unless treaty resourcing applies. Check the ratio per sale even on taxable Portuguese sales because EUR/USD basis differences can reduce the effective Portuguese tax rate below 10 percent.
- Record acquisition dates, cost basis in EUR and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the EUR result looks flat.
- Reconcile Portuguese Anexo G/G1 and Anexo J capital transactions and any US Form 1099-B to US Form 8949 and Schedule D. Paying Portuguese tax on investment income does not by itself eliminate US tax because passive-category FTC limits, sourcing rules and NIIT apply separately.
- Include Portuguese bank accounts, brokerages, Certificados de Aforro/Tesouro, PPRs and cash-value insurance wrappers for FBAR and Form 8938 analysis even when Portugal withholds final tax at source or exempts the income.

## Apply the treaty with care

- Start from the saving clause in the US-Portugal tax treaty. A US citizen generally remains taxable by the United States on worldwide income, with relief mainly through exclusions, foreign tax credits and specific treaty exceptions. Verify exact article numbers and paragraph text in the IRS treaty documents before citing an article.
- Check treaty resourcing under the relief-from-double-taxation article when Portugal taxes US-source income (such as US dividends, US interest, US pensions or equity compensation). Reconcile domestic and treaty withholding limits on dividends and interest (verify current treaty text and protocol conditions).
- Classify pensions and social security benefits before applying the treaty. Check the treaty provisions for private pensions, social security benefits and government service pensions, and verify which provisions are carved out of the saving clause in the official treaty text before taking a position. Note that the treaty does not generally grant US Roth IRA tax-free status in Portugal or defer tax on contributions to Portuguese pension plans.
- Escalate employer occupational pensions (fundos de pensões): because the US-Portugal treaty lacks a general pension-contribution deferral article, employer contributions and growth in a non-qualified Portuguese pension plan can be currently taxable under IRC 402(b), with possible Form 3520 or 3520-A foreign trust reporting depending on plan structure.
- For self-employment in Portugal (recibos verdes / trabalhador independente), check the US-Portugal totalization agreement: US self-employment tax (Schedule SE) applies on top of Portuguese Segurança Social contributions unless a Certificate of Coverage (Certificado de Cobertura) is obtained from Segurança Social. Portuguese social security contributions are never creditable on Form 1116.
- Record any treaty-based return position and test whether Form 8833 disclosure is required. Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map with Portuguese return treatment, US return treatment, source country, currency conversion and foreign tax credit category for each item.
- Explain income taxed in Portugal but excluded in the United States, income taxed in the United States but exempt or lightly taxed in Portugal (for example under NHR, IFICI, local crypto exemptions or insurance wrappers) and income taxed in both.
- Reconcile the Nota de Liquidação de IRS and withholding records to the foreign tax credit claim. Explain refunds, Segurança Social, IMI, AIMI, Imposto do Selo, interest and penalties that are not creditable.
- Compare account lists across Portuguese statements, Modelo 3 Anexo J foreign account disclosures, FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate a US balance due through sourcing, NHR/IFICI exemptions, credit limits, NIIT, non-creditable levies, wrapper or PFIC income, US-source income, timing and currency effects before calling it an error.
- Read [the Portugal issue guide](references/portugal-us-issues.md) before the dry run comparison.

## Document access

- Work from Portuguese documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of NIF, NISS, Cartão de Cidadão numbers, account numbers and other identifiers not needed for the arithmetic.
- Do not ingest unredacted Modelo 3, Nota de Liquidação or bank PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [Portal das Finanças (Autoridade Tributária e Aduaneira)](https://www.portaldasfinancas.gov.pt/) for Portuguese IRS filing, forms and official tax guidance. Verify current-year rules in Portuguese when English summaries are incomplete.
- [IRS Portugal tax treaty documents](https://www.irs.gov/businesses/international-businesses/portugal-tax-treaty-documents) for the US-Portugal income tax convention and protocol. Verify the official text before citing an article.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for foreign tax credit and treaty resourcing guidance.
- Consult the Social Security Administration (SSA) US-Portugal Totalization Agreement guide and Segurança Social (Instituto da Segurança Social) for Certificate of Coverage procedures.

## Alternatives for better results

- Ask a qualified Portuguese contabilista certificado or tax lawyer for Portuguese treatment and a US expat tax professional for US treatment when the same item falls between the two systems. Give both the same income map.
- Keep Portuguese filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to learn which Portuguese documents actually drive the US return. Collect those documents early in later years, while keeping the full account inventory.
