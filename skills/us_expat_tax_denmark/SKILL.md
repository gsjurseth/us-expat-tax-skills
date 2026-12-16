# US Expat Tax - Denmark Overlay

> **Draft notice:** This overlay is a first draft and requires review by a qualified Danish and US cross-border tax adviser before reliance. Verify all current-year thresholds, deadlines, rates and treaty positions against primary sources.

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Denmark documents and questions. It does not replace the core workflow.
- The taxpayer reviews, signs and submits every return and payment. Obtain explicit opt-in and agree the scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) for each jurisdiction before preparing, filing or paying any return.
- Verify Danish rules with Skattestyrelsen and US treaty positions with the IRS treaty text and technical explanation for the tax year.
- Keep Danish CPR-nummer values, full bank account numbers and MitID credentials out of chat, memory and skill files.
- Record whether the user is tax resident in Denmark, tax resident in the United States or both under domestic law. Then apply the treaty only to the questions it actually answers.
- Escalate material or uncertain positions to a qualified US expat CPA or Danish tax adviser rather than guessing.

## Collect the Danish evidence

- Collect the Danish information return (Oplysningsskema, if required), final tax assessment (Årsopgørelse), preliminary tax assessment (Forskudsopgørelse) and third-party tax data summary (Skatteoplysninger / R75). Use the Danish names in the file index so the user can find each document again.
- Note the Danish tax year is the calendar year. Standard assessment notices typically appear in March, standard corrections are generally due in May and taxpayers with foreign income or self-employment filing an Oplysningsskema generally face a July deadline; verify current-year filing and residual tax (restskat) payment deadlines with Skattestyrelsen.
- Collect employer pay summaries, eIndkomst records, December payslip (lønseddel), benefit statements and records of A-skat and B-skat paid. Reconcile gross pay, taxable benefits, pension contributions and net deposits.
- Collect bank and brokerage annual statements (Årsoversigt) for every account. Record interest, dividends, sales, fees, foreign withholding and the maximum balance during the year.
- Collect pension statements by type (including PensionsInfo overview and provider Årsoversigt). Separate public pension (folkepension and ATP), occupational pension (arbejdsmarkedspension), private pension schemes and any US retirement account before deciding treatment.
- Collect housing and mortgage records when a home (ejerbolig), cooperative flat (andelsbolig), rental property, realkreditlån interest, refinancing (konvertering) or a sale is involved. Danish and US character and timing can differ.
- Use [the Denmark document list](templates/denmark-documents.md) and mark each item received, missing or not applicable.

## Map Danish amounts to US concepts

- Translate the document label and then classify the item under US rules. A Danish tax-free or mark-to-market taxed item can still be US income in a different year or category.
- Separate Danish municipal tax (kommuneskat), national income taxes (bundskat and, from the 2026 reform, mellemskat/topskat/top-topskat; verify current-year brackets) and share income tax (aktieindkomstskat) from non-creditable charges: property value tax (ejendomsværdiskat), land tax (grundskyld), ATP social contributions, interest and residual tax surcharges (restskattetillæg). Labour market contribution (arbejdsmarkedsbidrag / AM-bidrag, 8 percent) is generally treated as a non-creditable social charge, and church tax (kirkeskat) creditability is unsettled with no clear IRS authority — claim neither on Form 1116 routinely; escalate if material.
- Check whether the taxpayer uses the Danish researcher / high-earner expat scheme (forskerordningen under Section 48E-F of Kildeskatteloven: 27 percent tax after 8 percent AM-bidrag, 32.84 percent effective, for up to 84 months; verify current-year salary floor and eligibility). Split the 27 percent income-tax component from the AM-bidrag component for Form 1116, and compare FTC and FEIE carefully, as the flat gross rate and lack of Danish deductions change US credit utilization. Note the 84-month scheme ending can coincide with the 7-of-10-years exit-tax test.
- Check whether Danish tax was withheld (A-skat), paid provisionally (B-skat), assessed on Årsopgørelse, paid as restskat or refunded as overskydende skat. Match payment or accrual timing to the Form 1116 election and watch for IRC 905(c) redeterminations when refunds arrive.
- Convert salary and Danish tax with the rate required for that item. Keep DKK amounts visible so the user can trace every converted figure.
- Remember that US foreign tax credits do not offset the 3.8 percent Net Investment Income Tax (NIIT, Form 8960). Flag NIIT exposure whenever investment income exceeds the filing-status threshold.
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to Denmark from residence alone. Check whether shares fall under Danish Section 7P of Ligningsloven, which defers Danish tax until sale while the US may tax ordinary wages at vest or exercise.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check benefits, employer pension contributions and equity awards for different timing in Denmark and the United States.

## Handle Danish account wrappers carefully

- Identify Aktiesparekonto (ASK), ordinary brokerage accounts, børneopsparing (children's savings accounts), insurance wrappers (investeringsforsikring / livsforsikring) and pension accounts separately. Danish wrapper rules do not override US income character or realization rules.
- Do not assume Danish mark-to-market taxation (lagerbeskatning) inside an Aktiesparekonto or on accumulating funds removes US tax on underlying dividends, interest and realized gains, or automatically creates usable foreign tax credits. Mark-to-market Danish tax paid in a year without a US sale can create timing mismatches and unused credits.
- Check the IRC 865(g)(2) 10 percent foreign income tax test on each stock or fund sale. Ordinary Danish share sales taxed under realization rules normally pass, but a sale inside an Aktiesparekonto or of a lagerbeskattet security where little or no Danish tax is paid in the year of sale (or where currency or basis differences lower the effective rate) can fail the 10 percent test and become US-source unless treaty resourcing applies.
- Ask what each fund is, where it is organised and whether it is a US reporting fund. Treat Danish mutual funds (investeringsforeninger) and non-US ETFs (including UCITS ETFs) as a PFIC (Form 8621) escalation check.
- Treat Danish investment life insurance (investeringsforsikring / livsforsikring) as an escalation item: it rarely qualifies as life insurance under IRC 7702, so annual income can be ordinary income under IRC 7702(g), a 1 percent foreign insurance excise tax (Form 720, IRC 4371) can apply unless treaty-exempted, and underlying non-US funds need PFIC analysis.
- Record acquisition dates, cost basis in DKK and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the DKK result looks flat.
- Reconcile Danish share and fund reporting and any US Form 1099-B to US Form 8949 and Schedule D. High Danish share income tax does not by itself eliminate US tax because passive-category FTC limits, lagerbeskatning timing and NIIT apply separately.
- Include Danish accounts for FBAR and Form 8938 analysis even when Denmark taxes the account on a mark-to-market basis or exempts it locally (such as børneopsparing).

## Apply the treaty with care

- Start from the saving clause (Article 1(4) and exceptions in Article 1(5) of the US-Denmark treaty; verify current treaty text and protocol before citing any article). A US citizen usually remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and specific treaty exceptions.
- Check treaty resourcing (Relief from Double Taxation article; verify current treaty text) for US-source income taxed by Denmark. This can matter for dividends, interest, pensions, equity compensation and gains.
- Classify pensions and social security benefits before applying the treaty. Denmark is unusual: Article 18(1)(a) makes pension distributions (periodic or lump sum) taxable **only in the state where the pension scheme is established**, not the residence state, and only the Article 18(1)(c) deemed-arising rule — not 18(1)(a) itself — is carved out of the saving clause by Article 1(5)(a). So a Danish scheme pension paid to a US citizen in Denmark is taxed by Denmark and, via the saving clause, by the United States, with Article 23 credit/resourcing relief in its own Form 1116 category; a US scheme pension is generally not taxable by Denmark. Social security benefits (Article 18(2), such as US Social Security and Danish folkepension) are carved out and taxable only in the paying state; whether ATP falls under 18(1) or 18(2) must be verified. Government service pensions are Article 19. Verify treaty text and protocol before citing an article.
- Escalate Danish occupational and private pensions (arbejdsmarkedspension, ratepension, livrente, aldersopsparing) and annual pension yield tax (PAL-skat): the US-Denmark treaty has no pension-contribution deferral article, so employer or employee contributions and annual growth can be currently taxable under IRC 402(b) or grantor trust rules, with possible Form 3520 or Form 3520-A foreign trust reporting depending on plan structure. Do not assume aldersopsparing receives Roth-like US treatment.
- For self-employment in Denmark (such as enkeltmandsvirksomhed), check the US-Denmark Social Security Totalization Agreement: US self-employment tax (Schedule SE) applies unless a certificate of coverage is obtained from the Danish authority (Udbetaling Danmark). Danish social security charges are never creditable on Form 1116.
- Check dividend and interest withholding under domestic law and the treaty (generally portfolio dividend and interest articles; verify current treaty text). Reconcile the amount withheld with the amount claimed in each country.
- Check exit tax exposure before emigrating from Denmark: fraflytterskat generally applies if share/fund holdings are worth at least DKK 100,000 and the taxpayer was liable to Danish tax on share gains for at least 7 of the last 10 years (with exceptions, e.g. Section 7P shares); deferral (henstand) via form 04.065 generally requires security for a move to the United States and annual reporting by 1 July, and lagerbeskattede funds generally cannot be deferred (verify current-year rules). It can trigger Danish tax without a US realization event. Escalate before a move out of Denmark.
- Record any treaty-based return position (Form 8833) and whether disclosure is required. Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map with Danish return treatment, US return treatment, source country, currency conversion and foreign tax credit category for each item.
- Explain income taxed in Denmark but excluded in the United States, income taxed in the United States but exempt or mark-to-market taxed in Denmark, and income taxed in both.
- Reconcile Danish final tax on Årsopgørelse to the foreign tax credit claim. Explain refunds, kirkeskat, property taxes, social contributions, interest, surcharges and other non-creditable levies.
- Compare account lists across the Danish statements, FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate a small US balance due through sourcing, credit limits, NIIT, non-creditable levies, Aktiesparekonto or lagerbeskatning timing, pension contributions, US-source income, equity timing and currency effects before calling it an error.
- Read [the Denmark issue guide](references/denmark-us-issues.md) before the dry run comparison.

## Document access

- Work from Danish documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of CPR-nummer, account numbers and other identifiers not needed for the arithmetic.
- Do not ingest unredacted Årsopgørelse, Oplysningsskema, Skatteoplysninger or Årsoversigt PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [Skattestyrelsen (skat.dk)](https://skat.dk/) for Danish tax return rules, TastSelv deadlines, Aktiesparekonto, forskerordningen and fraflytterskat. Verify current-year rules in Danish when English pages are summarized.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing and credit limitation guidance.
- [IRS Denmark tax treaty documents](https://www.irs.gov/businesses/international-businesses/denmark-tax-treaty-documents) for the US-Denmark treaty, protocol and technical explanation. Verify the current document before citing an article.
- For certificates of coverage under the US-Denmark totalization agreement, consult Udbetaling Danmark (International Social Security) and the US Social Security Administration international agreements page.

## Alternatives for better results

- Ask Skattestyrelsen or a Danish revisor for the Danish treatment and a US expat professional for the US treatment when the same item falls between the systems. Give both the same income map.
- Keep Danish filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to learn which Danish documents actually drive the US return. Collect only those documents early in later years, while keeping the full account inventory.
