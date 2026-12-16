# US Expat Tax - France Overlay

> Draft notice: This France overlay is a first draft and requires review by a qualified French-US cross-border tax adviser before reliance.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds France documents and questions. It does not replace the core workflow.
- The taxpayer reviews, signs and submits every return and payment. Agree explicit scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) for each jurisdiction before filing or paying.
- Verify French rules with the Direction générale des Finances publiques (DGFiP) and US treaty positions with the IRS treaty text, protocols and technical explanation for the tax year.
- Keep French social security numbers (*numéro de sécurité sociale* / NIR), tax IDs (*numéro fiscal*), full IBAN or bank account numbers and `impots.gouv.fr` credentials out of chat, memory and skill files.
- Record whether the user is tax resident in France, tax resident in the United States or both under domestic law. Then apply the treaty only to the questions it actually answers.

## Collect the French evidence

- France uses a calendar tax year (January 1 to December 31). Annual returns are generally filed in spring (deadlines vary by French *département* and non-resident status) with final assessment in summer and any balance due in autumn; verify current-year rules.
- Collect the French income tax return (*Déclaration de revenus*, Formulaire 2042 and annexes such as 2042-C, 2047, 2074, 3916 / 3916-bis and 2042-IFI) and the final tax assessment notice (*Avis d'impôt sur les revenus*). Use the French names in the file index so the user can find each document again.
- Collect employer year-end pay summaries (*récapitulatif annuel* or December *bulletin de paie* showing annual cumulative *net imposable* and *prélèvement à la source* withheld), benefit statements and equity award records. Reconcile gross pay, taxable benefits, employee and employer social contributions and net deposits.
- Collect bank, brokerage and insurer annual tax statements (*Imprimé Fiscal Unique* / IFU, Formulaire 2561) and year-end account statements for every account. Record interest, dividends, sales, fees, foreign withholding and the maximum balance during the year.
- Collect pension statements (*attestation fiscale*) by type. Separate French state and mandatory complementary pensions (*Assurance retraite* / CNAV, Agirc-Arrco), civil service pensions, *Plan d'Épargne Retraite* (PER) and any US retirement account before deciding treatment.
- Collect housing, rental, real estate wealth tax (*Impôt sur la fortune immobilière* / IFI) and departure records when French property, a EUR mortgage, a *Société Civile Immobilière* (SCI) or French exit tax is involved.
- Use [the France document list](templates/france-documents.md) and mark each item received, missing or not applicable.

## Map French amounts to US concepts

- Translate the document label and then classify the item under US rules. A French tax-exempt item (such as *Livret A* interest or gains inside a mature PEA) is still reportable on the US return.
- Separate French progressive income tax (*impôt sur le revenu*), flat tax (*prélèvement forfaitaire unique* / PFU) income-tax portion and high-income surtax (*Contribution Exceptionnelle sur les Hauts Revenus* / CEHR) from social security contributions (*cotisations sociales*), *prélèvements sociaux* (CSG, CRDS and *prélèvement de solidarité*), IFI wealth tax, *taxe foncière* and penalties. Test each levy for foreign tax credit eligibility under current-year IRS guidance.
- Distinguish *prélèvement à la source* (withholding and instalments during the year) from the final net tax on the *Avis d'impôt*. Reconcile cash versus accrual election timing, joint *foyer fiscal* allocation between spouses and subsequent refunds or adjustments.
- Compare the Foreign Tax Credit (FTC) against the Foreign Earned Income Exclusion (FEIE). French marginal rates are often higher than US rates, but the French *quotient familial* (family parts) can lower French effective rates for households with children; model both options rather than assuming FTC always eliminates US tax.
- Note that foreign tax credits under the Internal Revenue Code do not offset the 3.8 percent Net Investment Income Tax (NIIT). A treaty-based credit against NIIT under the US-France treaty was rejected by the Tax Court in Toulouse and, in August 2026, by the Federal Circuit in Christensen (verify any further appeal); escalate any proposed treaty-based credit against NIIT rather than claiming it as routine.
- Convert salary, investment income and French tax using the exchange rate required for each item. Keep EUR amounts visible so the user can trace every converted figure.
- Split wages and equity compensation (RSUs, *actions gratuites*, BSPCE, stock options, bonuses) by work location when US workdays or a US employer are involved. Do not source the whole amount to France from residence alone. Check French qualified equity regimes separately, as they do not confer US tax-free or qualified status.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check French IFI real estate wealth tax (not a creditable income tax) and French exit tax (CGI art. 167 bis) when leaving France after long-term residence; escalate departure planning because timing mismatches between French deemed disposal and US actual sale can cause double taxation.
- Check the impatriate regime (CGI art. 155 B) for employees recruited from abroad who were not French tax resident in the five preceding calendar years: it can exempt the impatriation premium (or a flat 30 percent of pay), pay for foreign workdays within caps, and 50 percent of certain foreign passive income from French income tax until 31 December of the eighth year after duties begin (social levies still apply to passive income; verify current-year conditions). Exempt French tax means less French tax to credit in the US, so model FEIE against FTC rather than assuming the exemption helps overall.

## Handle French account wrappers carefully

- Identify regulated savings accounts separately: *Livret A*, LDDS and LEP interest is French tax-exempt, but PEL (and CEL) interest is generally French-taxable (for plans opened since 2018 from the first year; older plans have transitional exemptions, and social levies apply), so do not group the PEL with the exempt livrets. Separate equity savings plans (*Plan d'Épargne en Actions* / PEA and PEA-PME), *assurance-vie* contracts, employee savings plans (PEE, PERCO), retirement plans (PER) and ordinary brokerage accounts. French tax exemptions do not carry over to the US return.
- Treat a PEA as transparent for US tax purposes: dividends and realized capital gains inside a PEA are currently taxable on the US return each year. Because realized gains inside a PEA generally bear no French income tax at the time of sale (and remain exempt from French income tax after the statutory holding period), they fail the IRC 865(g)(2) 10 percent foreign-tax test and are US-source unless treaty resourcing applies. Check ordinary PFU sales per transaction as well, because currency or basis differences can drop French income tax below 10 percent of the USD gain.
- Treat every *assurance-vie* contract as an escalation item: it rarely qualifies as life insurance under IRC 7702, so annual buildup can be ordinary income under IRC 7702(g), the 1 percent foreign insurance excise tax (Form 720, IRC 4371) can apply unless treaty-exempted, and underlying *unités de compte* (French funds) require PFIC analysis.
- Ask what each fund is, where it is organised and whether it is a US reporting fund. Treat French and European pooled funds (*OPCVM*, *SICAV*, *FCP*, *FCPE*, *SCPI*, UCITS ETFs) as a PFIC (Form 8621) escalation check.
- Escalate French corporate or property structures (*SCI*, *SARL*, *SAS*, *SASU*, *EURL*) for US international information return exposure (Forms 5471, 8865, 8858 or 3520).
- Record acquisition dates, cost basis in EUR and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the EUR result looks flat.
- Reconcile French IFU and Formulaire 2074 capital gain statements plus any US Form 1099-B to US Form 8949 and Schedule D. French capital gains tax does not by itself clear the US return because passive-category credit limits, sourcing rules and NIIT apply separately.
- Include French bank accounts, regulated livrets, PEAs, *assurance-vie* contracts (cash surrender value) and individual pension accounts in FBAR and Form 8938 analysis even when France exempts the income.

## Apply the treaty with care

- Start from the saving clause (US-France treaty Article 29). A US citizen usually remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and specific treaty exceptions.
- Check Article 24 relief from double taxation and treaty resourcing for US-source income of a US citizen resident in France. Watch for the French *crédit d'impôt égal à l'impôt français* under Article 24(1)(b) for listed US-source items of a US citizen who is compliant with US tax obligations (verify the item is on the list): when France grants a tax credit equal to French tax on that item, France collects no net tax on it, so no French tax on that item is available as a US foreign tax credit, although the income may still affect the French rate on other income.
- Classify pensions and social security benefits before applying the treaty. Under the US-France treaty, Article 18(1) assigns social security benefits and pension distributions (periodic or lump sum) arising in one state to that state only, and Article 18(1) is excepted from the saving clause by Article 29(3)(a), so a French pension is taxable only in France and a US pension or US Social Security only in the US, even for a US citizen (France then applies its Article 24 credit mechanism, which is also why a qualified Roth distribution can be effectively French tax-free if declared correctly; verify). Article 19 covers government service remuneration and pensions. Verify the current treaty text, 2004 and 2009 protocols and technical explanation before citing an article or relying on a carve-out.
- Escalate *Plan d'Épargne Retraite* (PER), PEE/PERCO and non-standard French employer retirement plans. Article 18(2) contribution relief is narrow: it covers contributions to a plan established in the other state by a person employed or self-employed in a state of which they are not a national, who belonged to the plan before arriving, where the competent authority accepts the plan generally corresponds; it does not shelter contributions to or growth inside a French PER held by a French resident. Test employer contributions and growth under IRC 402(b), PFIC rules and Form 3520 / 3520-A foreign trust reporting, and separate mandatory French schemes (*Assurance retraite*, Agirc-Arrco) from voluntary PER/PEE arrangements before deciding.
- For self-employment in France (such as *micro-entreprise* or *profession libérale*), check the US-France totalization agreement: US self-employment tax (Schedule SE) applies unless a certificate of coverage is obtained from the French authority (CLEISS / URSSAF). French social security *cotisations* are never creditable on Form 1116.
- Check employment income (Article 15) and dividend and interest withholding (Articles 10 and 11) under domestic law and the treaty; verify current treaty text and protocols and reconcile amounts withheld in each country.
- Record any treaty-based return position (Form 8833) and whether disclosure is required. Escalate whenever the position is material or authority is unclear.

## Reconcile the two returns

- Build one income map with French return treatment, US return treatment, source country, currency conversion and foreign tax credit category for each item.
- Explain income taxed in France but excluded in the United States, income taxed in the United States but exempt or deferred in France (*Livret A*, PEA, *assurance-vie*, Roth/IRA mismatches) and income taxed in both.
- Reconcile the French *Avis d'impôt* and payment records to the US foreign tax credit claim. Explain *prélèvements sociaux* treatment, non-creditable *cotisations* and IFI, French treaty tax credits, spouse allocation on a joint *foyer fiscal* return and refunds.
- Compare account lists across French statements (including Formulaire 3916 / 3916-bis filings), FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate a small US balance due through sourcing, credit limits, non-creditable levies, NIIT, PEA or *assurance-vie* income, US-source income, timing and currency effects before calling it an error.
- Read [the France issue guide](references/france-us-issues.md) before the dry run comparison.

## Document access

- Work from French documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of *numéro de sécurité sociale* (NIR), *numéro fiscal*, IBANs, account numbers and other identifiers not needed for the arithmetic.
- Do not ingest unredacted *Avis d'impôt*, *Déclaration de revenus*, *bulletins de paie* or IFU PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [DGFiP - impots.gouv.fr](https://www.impots.gouv.fr) for official French individual tax forms, filing calendar and guidance. Verify current-year rules in French when English summaries are incomplete.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing and special foreign tax credit rules, including France.
- [IRS France tax treaty documents](https://www.irs.gov/businesses/international-businesses/france-tax-treaty-documents) for the US-France treaty, protocols and technical explanations. Verify the current document before citing an article.
- Consult the US Social Security Administration (SSA) international agreements pages and France's CLEISS / URSSAF guidance for US-France totalization agreement certificates of coverage.

## Alternatives for better results

- Ask a qualified French tax adviser (*avocat fiscaliste* or *expert-comptable*) for French treatment and a US expat tax professional for US treatment when an item falls between the systems. Give both the same income map.
- Keep French filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to learn which French documents actually drive the US return. Collect only those documents early in later years, while keeping the full account inventory.
