# Spain and US Tax Issue Guide

This guide lists questions to investigate. It is not a statement that every item applies to every taxpayer. Verify current-year Spanish national, regional and foral rules and US federal/state rules before taking a filing position.

## Documents, labels and calendar

- `Modelo 100`: Spanish individual income tax return (`Declaración de la Renta`, IRPF - `Impuesto sobre la Renta de las Personas Físicas`).
- `Modelo 151`: Special regime income tax return for inbound workers under the Beckham Law (`Régimen especial aplicable a los trabajadores desplazados a territorio español`; election filed on `Modelo 149`).
- `Modelo 210`: Nonresident income tax return (IRNR - `Impuesto sobre la Renta de no Residentes`).
- `Justificante de presentación` and `Carta de pago` / `Resolución de devolución`: Filing confirmation and payment or refund documentation for the self-assessed return (`autoliquidación`).
- `Liquidación provisional` / `Liquidación definitiva`: AEAT assessment notice if AEAT adjusts a filed return.
- `Datos fiscales`: Pre-populated tax data summary issued by AEAT.
- `Certificado de retenciones e ingresos a cuenta`: Annual employer or payer statement of gross income, withholdings and social contributions.
- `Nóminas`: Monthly payslips.
- `Información fiscal` / `Certificado fiscal anual`: Annual tax summary from a Spanish bank, broker, fund manager or insurer.
- `Modelo 714`: Wealth tax return (`Impuesto sobre el Patrimonio`).
- `Modelo 718`: Solidarity Tax on Large Fortunes (`Impuesto Temporal de Solidaridad de las Grandes Fortunas`, ITSGF; verify current-year applicability and thresholds).
- `Modelo 720` (and `Modelo 721`): Informational returns for foreign assets (and foreign virtual currencies) held outside Spain by general Spanish tax residents.
- `Plan de pensiones` / `Plan de pensiones de empleo`: Individual or employer-sponsored Spanish pension plan.
- `PIAS` / `SIALP` / `Seguros de vida ahorro`: Spanish tax-favored savings or life-insurance wrappers.

Tax year and deadlines: Spain uses the calendar year (1 January to 31 December). The `Modelo 100` (and `Modelo 714`) campaign typically runs from April through late June of the following year, with an optional split payment (commonly 60 percent at filing and 40 percent in early November); `Modelo 720` is typically due by 31 March, and `Modelo 718` (solidarity tax) has a separate window typically running 1 to 31 July of the following year, after `Modelo 714`. Verify exact current-year AEAT dates (and País Vasco or Navarra foral calendars if applicable).

Keep the Spanish label in the evidence ledger, add an English translation and then classify the item under US rules.

## Spanish tax creditability

Separate at least these amounts:

- Net Spanish IRPF on the general base (`base imponible general`, combining state and autonomous community portions).
- Net Spanish IRPF on the savings base (`base imponible del ahorro`).
- Special regime income tax (`Modelo 151`) or nonresident income tax (`Modelo 210`).
- Spanish withholding (`retenciones e ingresos a cuenta`) on wages, dividends, interest or fund redemptions.
- Employee and self-employed (`autónomo` RETA) Seguridad Social contributions.
- Wealth tax (`Impuesto sobre el Patrimonio`, `Modelo 714`) and Solidarity Tax (`Modelo 718`).
- Municipal property tax (`IBI` - `Impuesto sobre Bienes Inmuebles`), local garbage fees (`tasa de basuras`), municipal land-value tax (`Plusvalía municipal` / IIVTNU) and property transfer or stamp taxes (`ITP`, `AJD`).
- Late-filing surcharges (`recargos`), interest (`intereses de demora`) and penalties (`sanciones`).

Do not claim the combined total paid to Spanish authorities as a foreign tax credit without testing each component, the US income category it relates to, the year it is treated as paid or accrued and later refunds.

Spanish return line-item traps:

- `Impuesto sobre el Patrimonio` (`Modelo 714`) and `Impuesto Temporal de Solidaridad de las Grandes Fortunas` (`Modelo 718`) are net-wealth taxes, not creditable income taxes on Form 1116.
- Seguridad Social contributions (employee payroll deductions and `autónomo` RETA quotas) are never creditable on Form 1116.
- `IBI` and municipal fees are property or local levies, not creditable foreign income taxes (though potentially relevant to rental expenses or itemized deductions subject to US caps).
- Spanish IRPF attributable to deemed/imputed rental income (`imputación de rentas inmobiliarias`) relates to income the US does not recognize; do not blindly pool it against unrelated US income without checking category and allocation rules.
- Timing trap: `Modelo 100` balances are typically paid in June and November of year+1. Under the cash method on Form 1116, year+1 payments are credited in year+1, which can mismatch against year-1 US tax unless the accrual election is made (irreversible once elected) or estimated/withheld taxes match. A subsequent refund (`devolución`) or `Liquidación provisional` can trigger an IRC 905(c) foreign tax redetermination.
- NIIT trap: Statutory foreign tax credits do not offset the 3.8 percent Net Investment Income Tax (Form 8960); a treaty-based NIIT credit is a disclosed, professionally reviewed position, not routine.

## Investment funds, traspasos and insurance wrappers

Spanish domestic tax deferral or exemption does not remove US tax on dividends, interest or capital gains.

Investigate:

- **Non-US funds (`Fondos de inversión`, UCITS ETFs, SICAVs):** Non-US pooled investment vehicles are generally Passive Foreign Investment Companies (PFICs) under IRC 1297, requiring Form 8621 and exposing the taxpayer to punitive excess-distribution taxation unless a timely election (such as mark-to-market for marketable stock or QEF where statements exist) is available and made.
- **`Traspasos` (fund-to-fund switches):** Spanish IRPF defers capital gains when switching between qualifying `fondos de inversión`. The US treats the switch as a taxable sale and purchase. Because zero Spanish tax is paid at the time of the `traspaso`, there is no current Spanish tax to credit, the gain fails the IRC 865(g)(2) 10 percent test (making it generally US-source), and PFIC excess-distribution rules may apply.
- **IRC 865(g)(2) 10 percent sourcing test:** Ordinary capital gains on shares taxed under Spain's `base del ahorro` (rates starting at 19 percent; verify current-year brackets) generally pass the 10 percent test and are foreign-source. Test each sale individually: EUR/USD currency swings, Spanish capital-loss carryforwards, `traspasos`, or Beckham Law exclusions can reduce the effective Spanish tax on the US-dollar gain below 10 percent, flipping the gain to US-source.
- **`PIAS`, `SIALP` and `unit-linked` insurance wrappers:** Rarely qualify as life insurance under IRC 7702. Check annual ordinary income inclusion on inside build-up under IRC 7702(g), the 1 percent foreign insurance excise tax on Form 720 (IRC 4371) unless exempt, PFIC look-through on underlying non-US funds, and FBAR/Form 8938 reporting. Escalate.

## Special regimes, wealth tax and exit tax

- **Beckham Law (`Modelo 149` / `Modelo 151`):** Optional special regime for qualifying inbound workers, directors or remote workers (verify current-year eligibility, duration and rate brackets). Taxes Spanish-source income and worldwide employment income at flat/tiered rates while generally excluding non-Spanish passive income and limiting wealth tax to Spanish assets. For a US citizen, worldwide income remains fully taxable in the US, excluded non-Spanish dividends/interest/gains carry zero Spanish FTC (and gains fail IRC 865(g)(2)), and AEAT generally will not issue a treaty tax-residency certificate. Escalate before relying on any treaty article under this regime.
- **Wealth tax (`Modelo 714`) and Solidarity Tax (`Modelo 718`):** Autonomous communities set regional exemptions and rebates for `Impuesto sobre el Patrimonio` (and País Vasco and Navarra apply separate foral rules), while the national Solidarity Tax can apply above its high-net-worth threshold regardless of regional rebates (verify current-year rules and thresholds). Neither tax is creditable on Form 1116.
- **Spanish exit tax (`impuesto de salida`):** Long-term Spanish tax residents (generally resident in Spain for at least 10 of the preceding 15 tax years) who hold shares or fund participations above statutory value or ownership thresholds can face a Spanish deemed-disposal tax on unrealized gains upon losing Spanish tax residency (verify current-year thresholds and deferral options). Because the US does not tax unrealized gains on departure from Spain, this creates severe double-taxation and FTC-timing risk. Escalate well before changing tax residence.
- **Matrimonial property and joint filing:** Spain's default matrimonial regime varies by region (community property, `sociedad de gananciales`, in much of Spain; separation regimes in Catalonia and elsewhere, and couples can elect otherwise). With a nonresident alien spouse, check IRC 879 community-income allocation before assuming all investment income is the US citizen's. A Spanish joint return (`declaración conjunta`) does not change US filing status.
- **Regional and foral variations:** Spanish IRPF brackets, deductions, wealth tax and inheritance/gift tax (`Impuesto sobre Sucesiones y Donaciones`) vary significantly across Spain's Autonomous Communities and the foral territories of País Vasco and Navarra. Always confirm the taxpayer's region of residence.

## Pensions and social security

Classify each retirement stream before applying the 1990 US-Spain treaty and 2013 Protocol (verify the official treaty text before citing specific articles):

- **Spanish Seguridad Social and US Social Security:** Article 20(1)(b) of the US-Spain treaty lets the paying state tax social security benefits paid to a resident of the other state (or a US citizen); it is not an exclusive-taxation rule. Spain taxes its residents on US Social Security as employment income and relieves double taxation by crediting US tax actually paid, within treaty limits (verify current treaty text and AEAT/DGT rulings). Do not copy another country's exclusive residence- or paying-state rule into a Spain return. Escalate material benefit streams.
- **Pension-fund growth (Article 20(5)):** The 2013 Protocol generally defers residence-state tax on income earned inside a pension fund established in the other state until it is paid out (for example, Spain does not currently tax growth inside a US 401(k) or IRA). It does not exempt contributions, and it does not make a Roth IRA distribution tax-free in Spain; verify how the fund and distribution are classified before relying on it.
- **`Planes de pensiones` (individual or `planes de pensiones de empleo`) and `PPA`:** Spanish tax deductions for contributions do not automatically translate into US deductions. Employer contributions and inside growth raise IRC 402(b) current-taxation issues, potential PFIC exposure on underlying funds, and Form 3520 / 3520-A foreign trust reporting depending on plan structure. Escalate.
- **US retirement accounts held by a Spanish resident:** Spain's domestic classification of US IRAs, Roth IRAs and 401(k)s (particularly Roth IRA distributions, which Spain may not treat as tax-free, and whether balances count for wealth tax or `Modelo 720`) requires local Spanish advice. Escalate.
- **Government service pensions:** Covered under a separate treaty article; check citizenship and saving-clause interaction carefully.
- **Self-employment (`autónomos`):** Check the US-Spain Social Security Totalization Agreement. US self-employment tax (Schedule SE) applies unless a certificate of coverage is obtained from Spain's TGSS. Spanish Seguridad Social contributions are never creditable on Form 1116.

## Equity compensation and US workdays

For RSUs, stock options, ESPP and bonuses:

- Record grant, vest, exercise and sale dates.
- Record the employer entity and payroll country.
- Split compensation by workdays in Spain, each US state and other countries over the relevant earning period.
- Check Spanish special rules (such as partial exemptions for qualifying employee share deliveries up to statutory annual caps or irregular multi-year income reductions -- verify current-year rules) that can reduce Spanish tax relative to US tax and create basis or effective-rate mismatches.
- Reconcile Spanish withholding, US withholding and any employer tax equalisation.
- Track US and Spanish cost basis after vest or exercise so the same amount is not taxed twice upon sale.

US workdays can create US-source federal and state compensation even for a Spanish tax resident, and many US states allow no foreign tax credit.

## Property and housing

- Separate a primary residence (`vivienda habitual`), second or holiday home, and rental property, whether located in Spain or the United States.
- **Imputed rental income (`imputación de rentas inmobiliarias`):** Spain taxes empty or non-primary residential properties (including US second homes owned by general Spanish residents) on a deemed percentage of cadastral or reference value. This is not US income; track the related Spanish tax separately.
- **EUR mortgage currency gain (IRC 988):** Repaying or refinancing a EUR-denominated mortgage when the EUR has weakened against the USD can trigger ordinary foreign-currency gain under IRC 988. The IRC 121 primary-residence exclusion does not shield IRC 988 mortgage gain, while a currency loss on a personal mortgage is nondeductible.
- **Sales and reinvestment relief:** Check Spanish primary-residence reinvestment relief or age-based exemptions against US IRC 121 exclusion, basis, depreciation recapture and EUR/USD currency rules.
- Do not claim `IBI`, transfer taxes or municipal fees as Form 1116 foreign income taxes; check `Plusvalía municipal` treatment carefully rather than assuming creditability.

## Account reporting

Build one master account inventory and apply both US and Spanish reporting regimes separately:

- **US FBAR (FinCEN Form 114):** Foreign financial accounts, maximum balance during the year, joint ownership and signature authority. Spanish bank accounts, brokerage accounts, `fondos de inversión`, cash-value insurance (`PIAS`/`unit-linked`) and individual `planes de pensiones` generally need FBAR review; public Seguridad Social entitlement is generally not an FBAR account. Verify current-year rules for pure-crypto vs hybrid accounts.
- **US Form 8938:** Specified foreign financial assets above filing thresholds. The higher thresholds for taxpayers living abroad require meeting the IRC 911(d)(1) bona fide residence or physical presence test, not merely holding a Spanish address.
- **US Schedule B:** Foreign account and foreign trust questions.
- **Spain `Modelo 720` (and `Modelo 721`):** General Spanish tax residents (not typically Beckham Law taxpayers) must check Spanish informational reporting for bank accounts, securities/funds/insurance, real estate and virtual currencies located outside Spain (including US accounts) above statutory thresholds (verify current-year thresholds and rules).

Explain differences clearly: US accounts may appear on Spain's `Modelo 720` while Spanish accounts appear on US FBAR and Form 8938.

## Small balance due investigation

Work through this order:

1. Rebuild total US tax before credits, including Alternative Minimum Tax and the 3.8 percent NIIT (Form 8960).
2. Identify US-source and foreign-source income by Form 1116 category.
3. Test FEIE versus FTC eligibility, stacking effects and whether a prior FEIE revocation restricts re-election.
4. Split Spanish tax paid into creditable IRPF versus non-creditable wealth tax, Seguridad Social, `IBI`, imputed-rent tax and surcharges.
5. Check treaty resourcing for Spanish tax on US-source income (and confirm the taxpayer is not on the Beckham Law).
6. Check `traspasos`, PFIC funds, `PIAS`/`unit-linked` policies, `planes de pensiones` and Beckham Law excluded investment income.
7. Check equity compensation sourcing, US workdays and IRC 865(g)(2) 10 percent sourcing on capital gains.
8. Check payment timing (June/November `Modelo 100` payments under cash vs accrual Form 1116), refunds, exchange rates and US estimated payments.
9. Separate US federal tax, US state tax, interest and penalties.

Only after that bridge is complete should the result be called unexpected.
