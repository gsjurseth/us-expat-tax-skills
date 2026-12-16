# US Expat Tax - Spain Overlay

> **Draft notice:** This Spain overlay is a first draft and must be reviewed by a qualified Spanish and US cross-border tax adviser before relying on it for filing positions. Verify current-year Spanish and US rules before taking action.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Spain documents and questions. It does not replace the core workflow.
- The taxpayer reviews, signs and submits every return and payment. Agree explicit scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) separately for US federal, each US state and Spain before preparing, filing or paying anything.
- Verify Spanish rules with the Agencia Estatal de Administración Tributaria (AEAT) -- or the relevant Hacienda Foral if resident in País Vasco (Álava, Gipuzkoa, Bizkaia) or Navarra -- and verify US treaty positions against the official 1990 US-Spain treaty, the 2013 Protocol and IRS technical explanations for the tax year.
- Keep Spanish DNI, NIE, NIF, full IBAN or account numbers, and Cl@ve or digital certificate credentials out of chat, memory and skill files.
- Record whether the user is tax resident in Spain under general IRPF rules, taxed under the special inbound worker regime (Beckham Law, Modelo 151), nonresident in Spain, or dual-resident under domestic law. Apply the treaty only to the questions it actually answers.

## Collect the Spanish evidence

- Spain uses a calendar tax year (1 January to 31 December). The annual income tax campaign (Campaña de la Renta) typically runs from April through late June of the following year, with an optional split payment (commonly 60 percent at filing and 40 percent in November); verify current-year AEAT deadlines and installment rules.
- Collect the filed Spanish income tax return (`Modelo 100` for IRPF, `Modelo 151` under the Beckham Law, or `Modelo 210` for nonresidents), the filing receipt (`Justificante de presentación`), `Datos fiscales`, payment or refund records (`Carta de pago`, `Resolución de devolución`), and any AEAT assessment (`Liquidación provisional` or `Liquidación definitiva`). Use the Spanish names in the file index so the user can find each document again.
- Collect employer annual withholding certificates (`Certificado de retenciones e ingresos a cuenta`), monthly payslips (`Nóminas`), benefit statements, Seguridad Social contribution records and equity award records. Reconcile gross pay, exempt benefits, pension contributions, withholdings and net deposits.
- Collect bank, broker and fund annual tax statements (`Información fiscal` or `Certificado fiscal anual`) for every account. Record interest, dividends, sales, fund switches (`traspasos`), fees, Spanish withholding (`retenciones`) and maximum balances during the year.
- Collect pension and insurance statements by type. Separate Spanish Seguridad Social benefits, employer or individual `Planes de pensiones`, `PIAS`, `SIALP`, `unit-linked` insurance and any US retirement account before deciding treatment.
- Collect wealth tax (`Modelo 714` in the Renta campaign, and `Modelo 718` if applicable -- it has a separate filing window, typically 1 to 31 July of the following year; verify current-year dates) and foreign-asset filings (`Modelo 720`, and `Modelo 721` for foreign crypto if applicable; typically due by 31 March -- verify current-year rules) plus housing records when a home, rental property, imputed rental income (`imputación de rentas inmobiliarias`), mortgage interest or a sale is involved.
- Use [the Spain document list](templates/spain-documents.md) and mark each item received, missing or not applicable.

## Map Spanish amounts to US concepts

- Translate the Spanish label and then classify the item under US rules. A Spanish tax-deferred or exempt item (such as a fund `traspaso`, Beckham Law excluded foreign investment income, or an IRPF-exempt benefit) can still be current US income.
- Separate Spanish IRPF income tax (general base and savings base, net of deductions and withholdings) from non-creditable levies: Seguridad Social contributions, wealth tax (`Impuesto sobre el Patrimonio`), solidarity tax (`Impuesto Temporal de Solidaridad de las Grandes Fortunas`), municipal property tax (`IBI`), `Plusvalía municipal`, transfer taxes (`ITP`/`AJD`), municipal fees, surcharges (`recargos`), interest and penalties. Test each amount for foreign tax credit eligibility.
- Check whether Spanish tax was withheld during the year, paid in June or November of the following year, refunded or adjusted on audit. Apply the Form 1116 cash or accrual method consistently; the accrual election is irrevocable without IRS consent, not a year-by-year choice. Watch for IRC 905(c) redeterminations.
- Convert salary, investment items and Spanish tax using the exchange rate required for that item. Keep EUR amounts visible so the user can trace every converted figure.
- Split wages and equity compensation by workdays in Spain, the United States and other countries when US workdays or a US employer are involved. Do not source the whole amount to Spain from residence alone.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check FEIE versus Form 1116 carefully. Spanish general-base IRPF rates are often higher than US rates, so Form 1116 frequently beats FEIE for general wages, whereas lower brackets or Beckham Law cases need a side-by-side comparison. Remember that statutory foreign tax credits do not offset the 3.8 percent Net Investment Income Tax (NIIT); any treaty-based NIIT credit position needs disclosure and professional review.

## Handle Spanish account wrappers carefully

- Identify ordinary brokerage accounts, Spanish/EU `Fondos de inversión` (and UCITS ETFs), `Planes de pensiones`, `PPA`, `PIAS`, `SIALP` and `Seguros de vida ahorro` / `unit-linked` policies separately. Spanish tax deferral does not remove US tax on the underlying income.
- Treat a Spanish `traspaso` (tax-deferred switch from one qualifying `fondo de inversión` to another) as a taxable disposition for US purposes. Because zero Spanish tax is paid on the switch, the US gain fails the IRC 865(g)(2) 10 percent test and is generally US-source, while the underlying non-US fund triggers PFIC rules.
- Ordinary capital gains taxed in Spain's savings base (`base imponible del ahorro`) typically bear at least 19 percent Spanish tax (verify current-year brackets) and usually pass the IRC 865(g)(2) 10 percent test, but check per sale because EUR/USD basis differences, Spanish loss offsets or Beckham Law exclusions can drop the effective foreign tax on the US-dollar gain below 10 percent.
- Treat `PIAS`, `SIALP` and `unit-linked` life insurance wrappers as escalation items: they rarely qualify as life insurance under IRC 7702, so annual inside build-up can be ordinary US income under IRC 7702(g), a 1 percent foreign insurance excise tax (Form 720, IRC 4371) can apply unless exempt, and underlying non-US funds need PFIC analysis.
- Ask what each fund is, where it is domiciled and whether it is a US-domiciled fund. Treat non-US `fondos de inversión`, SICAVs and UCITS ETFs as a PFIC (Form 8621) escalation check.
- Record acquisition dates, cost basis in EUR and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the EUR result looks flat.
- Include Spanish accounts for FBAR and Form 8938 analysis even when Spain defers or exempts the account income, and remind the taxpayer separately that US accounts can trigger Spain's own `Modelo 720` (and `Modelo 721` for foreign crypto) if resident under general IRPF rules.

## Apply the treaty with care

- Start from the saving clause of the 1990 US-Spain income tax treaty (as amended by the 2013 Protocol). A US citizen generally remains taxable by the United States on worldwide income, with relief mainly through exclusions, foreign tax credits and specific treaty exceptions. Verify the current treaty and protocol text before citing any article number.
- Flag the Beckham Law (`Modelo 151`) treaty trap immediately: because Beckham Law taxpayers are taxed in Spain under nonresident-like territorial rules, AEAT generally does not issue a treaty tax-residency certificate, and treaty benefits (including tie-breaker or treaty resourcing as a Spanish treaty resident) are generally unavailable or contested. Escalate.
- Check treaty resourcing under the Relief from Double Taxation article for US-source income taxed by Spain (such as dividends, interest, pensions, equity compensation or gains) when the taxpayer is a full Spanish treaty resident.
- Classify pensions and social security benefits before applying the treaty. Separate Spanish Seguridad Social, US Social Security, private or occupational `Planes de pensiones`, US IRAs/Roth IRAs/401(k)s and government service pensions. Verify how the US-Spain treaty saving clause and pension/social-security articles apply to each stream. US-Spain social security wording differs from treaties with exclusive residence- or paying-state rules: Article 20(1)(b) lets the paying state tax social security benefits, and Spain also taxes its residents on them with relief for US tax actually paid (shared taxation; verify current text and AEAT/DGT practice). Article 20(5), added by the 2013 Protocol, generally defers residence-state tax on income earned inside a pension fund established in the other state until distribution (for example a US 401(k)/IRA while resident in Spain); it does not exempt contributions or make a Roth IRA distribution tax-free in Spain. Escalate Spanish taxation of US Roth IRA or traditional retirement distributions.
- Escalate `Planes de pensiones` (individual or `planes de pensiones de empleo`): contributions that reduce Spanish IRPF do not automatically reduce US taxable income, and employer contributions or account growth can raise IRC 402(b), PFIC and Form 3520 or 3520-A foreign trust reporting issues depending on plan structure.
- For self-employment in Spain (`autónomos` paying RETA), check the US-Spain Social Security Totalization Agreement: US self-employment tax (Schedule SE) applies on top of Spanish Seguridad Social contributions unless a certificate of coverage is obtained from Spain's Tesorería General de la Seguridad Social (TGSS), and Spanish social charges are never creditable on Form 1116.
- Check dividend and interest withholding under Spanish domestic law and the 2013 Protocol (verify current rates and exceptions in the treaty text). Reconcile the amount withheld with the amount claimed in each country.
- Record any treaty-based return position and check whether Form 8833 disclosure is required. Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map with Spanish return treatment (`base general`, `base del ahorro`, exempt or Beckham Law), US return treatment, source country, currency conversion and foreign tax credit category for each item.
- Explain income taxed in Spain but not on the US return (such as Spanish imputed rental income `imputación de rentas inmobiliarias`), income taxed in the US but deferred or excluded in Spain (such as `traspasos`, Beckham Law foreign passive income, or IRC 988 EUR mortgage currency gains) and income taxed in both.
- Reconcile Spanish final IRPF tax to the Form 1116 claim. Explain non-creditable wealth taxes, social charges, municipal taxes, refunds, surcharges and payment-year timing differences.
- Compare account lists across Spanish `Información fiscal`, `Modelo 720`, FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate a small US balance due through sourcing, credit limits, NIIT, non-creditable levies, `traspasos` or PFIC income, Beckham Law exclusions, US workdays, timing and currency effects before calling it an error.
- Read [the Spain issue guide](references/spain-us-issues.md) before the dry run comparison.

## Document access

- Work from Spanish documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of DNI, NIE, NIF, full IBAN or account numbers and other identifiers not needed for the arithmetic.
- Do not ingest unredacted `Modelo 100`, `Modelo 151`, `Modelo 714`, `Modelo 720`, `Datos fiscales` or bank `Información fiscal` PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [AEAT Sede Electrónica](https://sede.agenciatributaria.gob.es) for current-year Spanish Renta (`Modelo 100`), `Modelo 151`, `Modelo 714`, `Modelo 720` calendars and instructions. Verify regional autonomous community or foral (País Vasco, Navarra) rules separately.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing and creditability guidance.
- [IRS Spain tax treaty documents](https://www.irs.gov/businesses/international-businesses/spain-tax-treaty-documents) for the 1990 US-Spain treaty, 2013 Protocol and technical explanations. Verify the current document before citing an article.
- Consult the US Social Security Administration (SSA) International Programs page for Spain and Spain's Tesorería General de la Seguridad Social (TGSS) for totalization certificate-of-coverage procedures.

## Alternatives for better results

- Ask a qualified Spanish gestor or asesor fiscal for the Spanish IRPF, wealth tax and `Modelo 720` treatment and a US expat tax professional for the US return when an item falls between the two systems. Give both the same income map.
- Keep Spanish filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to identify which Spanish documents actually drive the US return (and check cash versus accrual FTC timing early), while keeping the full account inventory for FBAR, Form 8938 and `Modelo 720`.
