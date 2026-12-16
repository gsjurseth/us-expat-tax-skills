# US Expat Tax - Italy Overlay

> **Draft status:** This overlay is a first draft and requires review by a qualified Italian and US cross-border tax adviser before reliance.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Italy documents and questions. It does not replace the core workflow.
- The taxpayer reviews, signs and submits every return and payment. Confirm explicit opt-in and per-jurisdiction scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying anything in Italy, the US federal system or any US state.
- Verify Italian rules with Agenzia delle Entrate and US treaty positions with the IRS treaty text and technical explanation for the tax year.
- Keep Italian *codice fiscale* numbers, full IBAN or bank account numbers, SPID and CIE credentials out of chat, memory and skill files.
- Record whether the user is tax resident in Italy under domestic residency rules (verify current-year rules; *AIRE* registration concerns Italian citizens living abroad, so it matters for dual Italian-US citizens, while other foreign citizens normally deal with *anagrafe* residence registration and cancellation), tax resident in the United States or both under domestic law. Then apply the treaty only to the questions it actually answers.

## Collect the Italian evidence

- Collect the Italian income tax return (*Modello 730* or *Modello Redditi Persone Fisiche*, including *Quadro RW*, *Quadro RT*, *Quadro RM* and *Quadro RL* where filed; a *Modello 730* can now carry foreign assets and capital gains in *Quadro W* and *Quadro T* -- verify current-year scope), employer and payer certificates (*Certificazione Unica* / CU) and *Modello F24* payment receipts from the *Cassetto fiscale*. Use the Italian names in the file index so the user can find each document again.
- Collect any notices from Agenzia delle Entrate or Agenzia delle Entrate-Riscossione (*Avviso bonario* / *Comunicazione di irregolarità*, *Avviso di accertamento* or *Cartella di pagamento*), because Italy operates mainly by self-assessment and payment receipts rather than a single final notice.
- Note that the Italian tax year is the calendar year. Typical deadlines are *Modello 730* by 30 September, *Modello Redditi Persone Fisiche* by 31 October, and *saldo* plus first *acconto* payment by 30 June of the following year, but dates shift periodically; verify current-year rules before relying on payment or accrual timing.
- Collect employer pay summaries (*buste paga*), *Certificazione Unica*, benefit statements, *TFR* (*Trattamento di Fine Rapporto*) accrual records and records of *ritenute* (withholding). Reconcile gross pay, taxable benefits, pension contributions and net deposits.
- Collect bank and brokerage annual statements (*Estratto conto annuale*, *Estratto conto titoli*, *CUPE* dividend certificates and *Certificazione delle minusvalenze*) for every account. Identify whether each account is under *regime amministrato*, *regime gestito* or *regime dichiarativo*, and record interest, dividends, sales, fees, foreign withholding and the maximum balance during the year.
- Collect pension and insurance statements by type. Separate INPS public pension (*Estratto conto contributivo* and CU), *TFR*, supplementary pension funds (*previdenza complementare* such as *fondi pensione chiusi*, *fondi pensione aperti* and *PIP*), life or investment insurance (*polizze vita*) and any US retirement account before deciding treatment.
- Collect housing records when a home, rental property, mortgage interest or a sale is involved (*Visura catastale*, *Atto di compravendita*, *Contratto di locazione*, *Certificazione interessi passivi mutuo* and *IMU* F24 receipts). Check whether rental income uses *cedolare secca* or ordinary IRPEF.
- Use [the Italy document list](templates/italy-documents.md) and mark each item received, missing or not applicable.

## Map Italian amounts to US concepts

- Translate the document label and then classify the item under US rules. An Italian tax-exempt, substitute-taxed or special-regime item can still be fully taxable US income.
- Separate creditable Italian income taxes (IRPEF, *addizionale regionale*, *addizionale comunale*, *cedolare secca* and qualifying *imposta sostitutiva* on capital income) from non-creditable charges (INPS and professional *cassa* social contributions, IVIE, IVAFE, *imposta di bollo*, IMU, TARI, *canone RAI*, interest and *sanzioni*). Test each amount for foreign tax credit eligibility.
- Check whether Italian tax was withheld (*ritenute*), paid as balance (*saldo*) or advances (*acconti*) via *Modello F24*, offset by credits (*compensazione*), refunded or adjusted. Match payment dates or accrual years to the Form 1116 method.
- Convert salary, investment income and Italian tax from EUR using the rate required for that item. Keep EUR amounts visible so the user can trace every converted figure.
- Check special Italian regimes (*regime speciale per lavoratori impatriati*, *regime forfettario*, the 7 percent foreign pensioner regime and the new-resident flat-tax regime; verify current-year rules). Lower Italian tax under these regimes reduces available foreign tax credits and can leave a residual US tax bill; escalate flat-tax lump-sum creditability.
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to Italy from residence alone.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check benefits, *TFR* accruals, employer pension contributions and equity awards for different timing in Italy and the United States.

## Handle Italian account wrappers carefully

- Identify ordinary brokerage accounts (*regime amministrato*, *regime gestito* and *regime dichiarativo*), *PIR* (*Piani Individuali di Risparmio*), *polizze vita* (*Ramo I*, *Ramo III* unit-linked and *multiramo*) and *previdenza complementare* separately. The Italian wrapper does not automatically govern US income character or timing.
- Do not assume *PIR* tax-free treatment removes US tax on underlying dividends, interest or gains. A sale inside a tax-exempt *PIR* pays zero Italian capital gains tax, so it fails the IRC 865(g)(2) 10 percent test and the gain is US-source unless treaty resourcing applies. Check the 10 percent test per sale even on ordinary 26 percent *imposta sostitutiva* accounts, because Italian *minusvalenze* (loss carryforwards) or EUR/USD currency swings can push Italian tax below 10 percent of the US-computed gain.
- Flag *regime gestito* accounts carefully: Italy taxes annual net portfolio appreciation (*risultato maturato*), including unrealized gains, while the US taxes realized dividends, interest and sales. Reconcile realization timing and test Form 1116 creditability carefully.
- Treat *polizze vita* (especially *Ramo III* unit-linked and *multiramo* contracts) as an escalation item: they rarely qualify as life insurance under IRC 7702, so annual inside build-up can be ordinary income under IRC 7702(g), foreign insurance excise tax (Form 720, IRC 4371) can apply unless treaty-exempted, and underlying non-US funds require PFIC analysis.
- Ask what each fund is, where it is organised and whether it is a US reporting fund. Treat Italian *fondi comuni di investimento*, SICAVs and EU UCITS ETFs as a PFIC (Form 8621) escalation check.
- Ask about cryptoassets separately: Italian residents generally report holdings in *Quadro RW* (or *Quadro W* on the *730*) with an annual 0.2 percent value tax, and gains are taxed under a substitute-tax regime whose rate has changed in recent budgets. The annual value tax is not a creditable income tax; verify current-year rates, thresholds and reporting before classifying either amount.
- Record acquisition dates, cost basis in EUR and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the EUR result looks flat.
- Reconcile Italian capital gains records (*Quadro RT* or bank *regime amministrato* statements) and any US Form 1099-B to US Form 8949 and Schedule D. Paying Italy's 26 percent *imposta sostitutiva* does not eliminate US Net Investment Income Tax (NIIT), because foreign tax credits do not offset NIIT under US statutory rules.
- Include Italian accounts, *PIR* accounts, cash-value *polizze* and individual pension accounts in FBAR and Form 8938 analysis even when Italy exempts or withholds tax at source.

## Apply the treaty with care

- Start from the saving clause of the US-Italy income tax treaty. A US citizen generally remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and narrow treaty carve-outs. Verify the exact saving-clause exceptions in the current US-Italy treaty text and IRS technical explanation before claiming any exception.
- Check treaty resourcing for US-source income taxed by Italy (such as dividends, interest, pensions, equity compensation and gains) under the relief-from-double-taxation article.
- Classify pensions and social security benefits before applying the treaty. Distinguish private and occupational pensions, social security benefits (INPS and US Social Security) and government service pensions. Verify the exact treaty wording and saving-clause carve-outs before treating any pension or social security stream as exempt in either country.
- Escalate *previdenza complementare* (*fondi pensione* and *PIP*) and *TFR* transferred into pension funds: determine whether employer contributions or plan growth are currently taxable under IRC 402(b), whether Form 3520 or 3520-A foreign trust reporting applies, and whether the US-Italy treaty's cross-border pension contribution rules apply to the specific plan and taxpayer history.
- For self-employment (*partita IVA*) in Italy, check the US-Italy totalization agreement: US self-employment tax (Schedule SE) applies on top of Italian INPS or professional *cassa* contributions unless a certificate of coverage is obtained from the competent authority, and Italian social charges are never creditable on Form 1116.
- Check dividend and interest withholding under domestic law and the US-Italy treaty. Reconcile the amount withheld with the amount claimed in each country.
- Record any treaty-based return position and check whether Form 8833 disclosure is required. Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map with Italian return treatment, US return treatment, source country, EUR-to-USD conversion and foreign tax credit category for each item.
- Explain income taxed in Italy but excluded in the United States, income taxed in the United States but exempt or lightly taxed in Italy (*PIR*, *impatriati*, *forfettario*, *cedolare secca*) and income taxed in both.
- Reconcile Italian income tax paid or accrued (CU *ritenute* plus *Modello F24* payments net of refunds) to the foreign tax credit claim. Explain IVIE, IVAFE, *imposta di bollo*, IMU, INPS, refunds, interest and penalties that are not creditable.
- Compare account and asset lists across Italian *Quadro RW*, Italian bank statements, FBAR and Form 8938. Explain accounts or assets that appear in one list but not another.
- Investigate a small US balance due through sourcing, credit limits, NIIT, special Italian regimes, non-creditable levies, *PIR* or fund income, US-source income, timing and currency effects before calling it an error.
- Read [the Italy issue guide](references/italy-us-issues.md) before the dry run comparison.

## Document access

- Work from Italian documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of *codice fiscale*, IBANs, account numbers and other identifiers not needed for the arithmetic.
- Do not ingest unredacted *Modello 730*, *Modello Redditi Persone Fisiche*, *Certificazione Unica*, *Modello F24* or bank PDFs directly from a live email account, *Cassetto fiscale* or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [Agenzia delle Entrate](https://www.agenziaentrate.gov.it) for Italian individual return instructions (*Modello 730*, *Modello Redditi Persone Fisiche*, *Quadro RW*, IVIE and IVAFE). Verify current-year rules in Italian when English summaries are incomplete.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing and credit limitation guidance.
- [IRS Italy tax treaty documents](https://www.irs.gov/businesses/international-businesses/italy-tax-treaty-documents) for the US-Italy income tax treaty, protocol and technical explanation. Verify the current document before citing an article.
- Social Security Administration (US-Italy Totalization Agreement) and INPS for certificate-of-coverage procedures for employees and self-employed workers.

## Alternatives for better results

- Engage an Italian *commercialista* for Italian filings (*Modello Redditi PF*, *Quadro RW*, IVIE/IVAFE) and a US expat tax professional for the US return when an item falls between the systems. Give both the same income map.
- Keep Italian filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to learn which Italian documents actually drive the US return. Collect those documents early in later years, while keeping the full account and *Quadro RW* inventory.
