# US Expat Tax - Norway Overlay

> Draft status: This overlay is a first draft and requires review by a qualified Norwegian and US tax adviser before reliance on any specific filing position.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Norway documents and questions. It does not replace the core workflow.
- The taxpayer reviews, signs and submits every return and payment. Obtain explicit opt-in and agree scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) for each jurisdiction before preparing, filing or paying anything.
- Verify Norwegian rules, rates, thresholds and deadlines with Skatteetaten and US treaty positions with the IRS treaty text and 1980 protocol for the tax year.
- Keep Norwegian fødselsnummer, D-nummer, full bank account numbers and BankID or MinID credentials out of chat, memory and skill files.
- Record whether the user is tax resident in Norway, tax resident in the United States or both under domestic law. Then apply the treaty only to the questions it actually answers.

## Collect the Norwegian evidence

- Note the Norwegian calendar tax year (January 1 to December 31). Individual skattemelding filings are typically due April 30 (with a later date for business filers) and restskatt interest-free payment windows typically close around May 31; verify current-year deadlines with Skatteetaten.
- Check first whether the taxpayer is in the PAYE scheme (kildeskatt på lønn): many foreign workers in their first year or on short stays are placed on flat 25 percent withholding (verify current-year rate, income cap and opt-out deadline), receive no skattemelding or skatteoppgjør, and must split the PAYE amount between income tax and trygdeavgift before any Form 1116 claim — the split is not stated on the payslip, so escalate rather than crediting the full 25 percent.
- Collect the Norwegian tax return (skattemelding), final tax assessment (skatteoppgjør), tax deduction card (skattekort) and share statement (aksjeoppgaven). Keep the Norwegian names in the file index so the user can find each document again.
- Collect employer annual income and withholding summaries (sammenstilling from a-meldingen, formerly lønns- og trekkoppgave), payslips and benefit statements. Reconcile gross pay, taxable benefits, pension contributions, tax withheld and net deposits.
- Collect bank, brokerage and fund annual statements (årsoppgave) for every account. Record interest, dividends, sales, fees, foreign withholding and the maximum balance during the year.
- Collect pension statements by type. Separate Folketrygden (public social security), tjenestepensjon (occupational pension, including egen pensjonskonto), IPS (individuell pensjonssparing) and any US retirement account before deciding treatment.
- Collect housing, wealth and emigration records when a home, borettslag unit, rental property, NOK mortgage, formuesskatt assessment or planned move out of Norway is involved. Norwegian and US character and timing can differ.
- Use [the Norway document list](templates/norway-documents.md) and mark each item received, missing or not applicable.

## Map Norwegian amounts to US concepts

- Translate the document label and then classify the item under US rules. A Norwegian deferred, shielded or tax-free item can still be current US income.
- Separate Norwegian ordinary income tax (skatt på alminnelig inntekt), bracket tax (trinnskatt) and capital or share income tax from trygdeavgift (social security contribution), formuesskatt (net wealth tax), eiendomsskatt (municipal property tax), municipal fees, interest and penalties. Test each amount for foreign tax credit eligibility.
- Do not carry Norwegian skjermingsfradrag (shielding deduction) or the Norwegian upward adjustment factor (oppjusteringsfaktor) for share income into the US return. Report actual gross dividends and USD capital gains under US rules.
- Check whether Norwegian tax was withheld, assessed on skatteoppgjør, refunded or finally paid. Use payment records for the credit year and amount, and watch for later refunds that trigger IRC 905(c) redeterminations.
- Convert salary, investment items and Norwegian tax with the rate required for that item. Keep NOK amounts visible so the user can trace every converted figure.
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to Norway from residence alone.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check benefits, employer pension contributions and equity awards for different timing in Norway and the United States.

## Handle Norwegian account wrappers carefully

- Identify aksjesparekonto (ASK), IPS, fondskonto or investeringskonto (insurance wrappers), and ordinary brokerage accounts separately. Local deferral inside a Norwegian wrapper does not remove current US taxation.
- Inside an ASK, Norway defers tax on dividends and share gains until withdrawals exceed cost basis and shielding allowance (verify current-year ASK rules). The United States does not recognize ASK deferral: report dividends and realized gains annually on the US return.
- A share sale inside an ASK bears no Norwegian capital gains tax in the year of sale, so it fails the IRC 865(g)(2) 10 percent test and the gain is US-source unless treaty resourcing applies. Ordinary brokerage sales normally pass the 10 percent test, but check each sale individually because skjermingsfradrag or NOK-USD currency movement can reduce Norwegian tax on the US-dollar gain below 10 percent.
- Treat IPS as an escalation item: the US-Norway treaty has no pension-contribution deferral article for private plans, so contributions are not US-deductible, underlying non-US funds create PFIC issues, and the wrapper may require foreign trust analysis (Form 3520 or 3520-A).
- Treat fondskonto or investeringskonto (insurance-wrapped investment accounts) as an escalation item: they rarely qualify as life insurance under IRC 7702, so annual buildup can be ordinary income under IRC 7702(g), a 1 percent foreign insurance excise tax (Form 720, IRC 4371) can apply unless treaty-exempted, and underlying non-US funds require PFIC analysis.
- Ask what each fund is, where it is domiciled and whether it is a US-domiciled fund. Treat Norwegian and other non-US mutual funds and ETFs as a PFIC (Form 8621) escalation check.
- Record acquisition dates, cost basis in NOK and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the NOK result looks flat.
- Formuesskatt (Norwegian net wealth tax) is never a creditable foreign income tax on Form 1116.
- Escalate Norwegian exit tax (utflyttingsskatt) before a taxpayer leaves Norway: for departures on or after 20 March 2024 it taxes latent gains on shares and similar assets (including ASK/fondskonto holdings) above a NOK 3,000,000 allowance, payable immediately, in twelfths, or deferred up to 12 years with interest and generally security; returning to Norwegian residence within the period can cancel it for assets still held, and it is not adjusted for later foreign tax (verify current-year rules with Skatteetaten). This creates severe double-tax and basis-mismatch risks with the United States.
- Include ASK, IPS, fondskonto, ordinary accounts and individual-account pensions for FBAR and Form 8938 analysis even when Norway defers tax on the account.

## Apply the treaty with care

- Start from the saving clause (US-Norway treaty Article 22; verify the current treaty text and 1980 protocol before citing an article or paragraph). A US citizen generally remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and specific treaty exceptions.
- Check treaty resourcing and relief from double taxation (Article 23; verify protocol text) for US-source income taxed by Norway. This can matter for dividends, interest, pensions, equity compensation and gains.
- Classify pensions and social security benefits before applying the treaty. Under the US-Norway treaty, Article 19 social security payments are carved out of the saving clause and taxable only in the paying state, Article 18 covers private pensions and annuities (subject to the saving clause), and Article 17 covers governmental functions. Verify the current treaty text and 1980 protocol before relying on or citing an article.
- Escalate tjenestepensjon (occupational pension, including OTP and egen pensjonskonto): the treaty has no pension-contribution deferral article, so employer contributions and growth in a non-qualified Norwegian occupational pension can be currently taxable under IRC 402(b), with possible Form 3520 or 3520-A foreign trust reporting depending on plan structure.
- For self-employment in Norway, check the US-Norway totalization agreement: US self-employment tax (Schedule SE) applies on top of Norwegian trygdeavgift unless a certificate of coverage is obtained from NAV, and trygdeavgift is never creditable on Form 1116.
- Check dividend (Article 8, capped at 15 percent with no lower parent-company rate) and interest (Article 9, conditional exemption or 10 percent cap; verify protocol text) withholding under domestic law and the treaty. Reconcile tax withheld with the credit claimed in each country. Note the saving clause is Article 22(3), and the old treaty has no modern limitation-on-benefits or pension-contribution article.
- Record any treaty-based return position and evaluate Form 8833 disclosure. Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map with Norwegian return treatment, US return treatment, source country, currency conversion and foreign tax credit category for each item.
- Compare FEIE against FTC carefully: Norway's high marginal wage taxes often favor FTC over FEIE, and FTC cannot be claimed on income excluded under FEIE. Check NIIT (3.8 percent) separately, because foreign tax credits generally do not offset NIIT under domestic law and treaty relief against NIIT is an escalation item.
- Explain income taxed in Norway but excluded in the United States, income taxed in the United States but deferred or shielded in Norway (such as ASK or skjermingsfradrag), and income taxed in both.
- Reconcile skatteoppgjør final tax to the foreign tax credit claim. Remove trygdeavgift, formuesskatt, eiendomsskatt, fees, interest and penalties, and account for refunds or restskatt timing.
- Compare account lists across the Norwegian statements, FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate a small US balance due through sourcing, credit limits, NIIT, noncreditable levies, ASK or fund income, US-source income, timing and currency effects before calling it an error.
- Read [the Norway issue guide](references/norway-us-issues.md) before the dry run comparison.

## Document access

- Work from Norwegian documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of fødselsnummer, D-nummer, full account numbers and other identifiers not needed for the arithmetic.
- Do not ingest unredacted skattemelding, skatteoppgjør, sammenstilling or årsoppgave PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [Skatteetaten English portal](https://www.skatteetaten.no/en/) for skattemelding deadlines, tax rates, ASK, formuesskatt, utflyttingsskatt and foreign tax credit rules. Verify current-year rules in Norwegian when English guidance is abridged.
- NAV (Norwegian Labour and Welfare Administration) website for Folketrygden pension statements and certificates of coverage under the US-Norway totalization agreement.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing and credit limitation guidance.
- [IRS Norway tax treaty documents](https://www.irs.gov/businesses/international-businesses/norway-tax-treaty-documents) for the US-Norway treaty and 1980 protocol. Verify the current document before citing an article.

## Alternatives for better results

- Ask Skatteetaten or a Norwegian tax adviser for the Norwegian treatment and a US expat professional for the US treatment when an item falls between the systems. Give both the same income map.
- Keep Norwegian filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to identify which Norwegian documents actually drive the US return. Collect those documents early in later years while maintaining the full account inventory.
