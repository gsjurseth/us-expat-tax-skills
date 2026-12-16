# US Expat Tax - Sweden Overlay

## Use this with the core skill

- Read [US Expat Tax Preparation](../us_expat_tax/SKILL.md) first. This overlay adds Sweden documents and questions. It does not replace the core workflow.
- Verify Swedish rules with Skatteverket and US treaty positions with the IRS treaty text and technical explanation for the tax year.
- Keep Swedish personal identity numbers, full bank account numbers and BankID credentials out of chat, memory and skill files.
- Record whether the user is tax resident in Sweden, tax resident in the United States or both under domestic law. Then apply the treaty only to the questions it actually answers.

## Collect the Swedish evidence

- Collect the Swedish income tax return, final tax notice, preliminary tax calculation and statements of earnings and deductions. Use the Swedish names in the file index so the user can find each document again.
- Collect employer pay summaries, year end income statements, benefit statements and records of preliminary tax withheld. Reconcile gross pay, taxable benefits, pension contributions and net deposits.
- Collect bank and brokerage annual statements for every account. Record interest, dividends, sales, fees, foreign withholding and the maximum balance during the year.
- Collect pension statements by type. Separate public pension, occupational pension, private pension insurance and any US retirement account before deciding treatment.
- Collect housing records when a home, cooperative flat, rental income, mortgage interest or a sale is involved. Swedish and US character and timing can differ.
- Use [the Sweden document list](templates/sweden-documents.md) and mark each item received, missing or not applicable.

## Map Swedish amounts to US concepts

- Translate the document label and then classify the item under US rules. A Swedish tax free or standard taxed item can still be US income.
- Separate Swedish municipal and national income tax from employer social contributions, public service fees, property charges and other levies. Test each amount for foreign tax credit eligibility.
- Check whether Swedish tax was withheld, assessed, refunded or finally paid. Use payment records for the credit year and amount.
- Convert salary and Swedish tax with the rate required for that item. Keep SEK amounts visible so the user can trace every converted figure.
- Split wages and equity compensation by work location when US workdays or a US employer are involved. Do not source the whole amount to Sweden from residence alone.
- Identify US state filing exposure from workdays in each state the taxpayer worked in, and from prior residence, property or business ties. Agree per-state scope of assistance (`prepare_here`, `handle_externally`, or `out_of_scope`) before filing or paying any state return. Many states do not conform to FEIE or US treaties, allow no foreign tax credit, and test nonresident filing thresholds against worldwide income. Never falsify workdays or conceal state-source income.
- Check benefits, employer pension contributions and equity awards for different timing in Sweden and the United States.

## Handle Swedish account wrappers carefully

- Identify ISK, capital insurance, endowment insurance, pension insurance and ordinary brokerage accounts separately. The wrapper can change Swedish tax without changing US income character in the same way.
- Do not assume Swedish standard taxation inside an ISK creates a creditable foreign tax or removes US tax on dividends, interest and gains. Analyse the underlying income and the levy separately. Note the Swedish tax-free threshold for ISK and kapitalforsakring (SEK 150,000 from 2025, SEK 300,000 from 2026; verify for the year): it changes the Swedish standard tax, not US taxation of the underlying income.
- A share sale inside an ISK bears no Swedish capital gains tax on the gain, so it fails the IRC 865(g)(2) 10 percent test and the gain is US-source unless treaty resourcing applies. Ordinary K4 sales taxed at 30 percent normally pass the test; check it per sale, because currency or basis differences can change the ratio.
- Treat kapitalforsakring as an escalation item: it rarely qualifies as life insurance under IRC 7702, so annual income on the contract can be ordinary income under 7702(g), a 1 percent foreign insurance excise tax (Form 720, IRC 4371) can apply unless treaty-exempted, and underlying non-US funds need PFIC analysis.
- Ask what each fund is, where it is organised and whether it is a US reporting fund. Treat non US funds as a PFIC escalation check.
- Record acquisition dates, cost basis in SEK and USD, reinvested distributions and sales. Currency movement can create a US gain or loss even when the SEK result looks flat.
- Reconcile Swedish K4 sales and any US Form 1099-B to the US Form 8949 and Schedule D. Swedish capital gains tax at a higher rate does not by itself cover the US return, because the passive-category credit limit and NIIT apply separately.
- Include accounts for FBAR and Form 8938 analysis even when Sweden does not tax the account income directly.

## Apply the treaty with care

- Start from the saving clause. A US citizen usually remains taxable by the United States on worldwide income, with relief mainly through exclusions, credits and specific treaty exceptions.
- Check treaty resourcing for US source income taxed by Sweden. This can matter for dividends, interest, pensions, equity compensation and gains.
- Classify pensions and social security benefits before applying the treaty. Under the US-Sweden treaty, Article 19(2) social security benefits are carved out of the saving clause by Article 1(5)(a) and taxable only in the paying state, Article 19(1) private and occupational pensions remain subject to the saving clause, and Article 20 covers government service pensions. Verify the current treaty text and protocol before citing an article.
- Escalate tjanstepension: the treaty has no pension-contribution deferral article, so employer contributions to a non-qualified Swedish occupational pension can be currently taxable under IRC 402(b), with possible growth taxation and Form 3520 or 3520-A foreign trust reporting depending on plan structure.
- For self-employment in Sweden, check the US-Sweden totalization agreement: US self-employment tax applies on top of Swedish social contributions unless a certificate of coverage is obtained from the Swedish authority, and Swedish social charges are never creditable on Form 1116.
- Check dividend and interest withholding under domestic law and the treaty. Reconcile the amount withheld with the amount claimed in each country.
- Record any treaty based return position and whether disclosure is required. Escalate when the position is material or the authority is unclear.

## Reconcile the two returns

- Build one income map with Swedish return treatment, US return treatment, source country, currency conversion and foreign tax credit category for each item.
- Explain income taxed in Sweden but excluded in the United States, income taxed in the United States but standard taxed or untaxed in Sweden and income taxed in both.
- Reconcile Swedish final tax to the foreign tax credit claim. Explain refunds, interest, fees and levies that are not creditable.
- Compare account lists across the Swedish statements, FBAR and Form 8938. Explain accounts that appear in one list but not another.
- Investigate a small US balance due through sourcing, credit limits, noncreditable levies, ISK or fund income, US source income, timing and currency effects before calling it an error.
- Read [the Sweden issue guide](references/sweden-us-issues.md) before the dry run comparison.

## Document access

- Work from Swedish documents the taxpayer supplies from a private workspace outside this repository, after local pre-redaction of personnummer, account numbers and other identifiers not needed for the arithmetic.
- Do not ingest unredacted slutskattebesked, inkomstdeklaration or arsbesked PDFs directly from a live email account or cloud drive into a hosted model.
- Never create working folders, filled templates or exports inside a cloned copy of this skill repository.

## Websites

- [Skatteverket foreign tax settlement](https://www.skatteverket.se/4.676f4884175c97df4193071.html) for Swedish treatment of foreign tax and investment savings accounts. Verify the current year rules in Swedish when the English page is incomplete.
- [Skatteverket income tax return contents](https://www.skatteverket.se/4.7be5268414bea064694c76b.html) for the sections of the Swedish return and the statements behind them.
- [IRS foreign tax credit special issues](https://www.irs.gov/individuals/international-taxpayers/foreign-tax-credit-special-issues) for treaty resourcing, including Sweden.
- [IRS Sweden tax treaty documents](https://www.irs.gov/businesses/international-businesses/sweden-tax-treaty-documents) for the Sweden treaty and protocol. Verify the current document before citing an article.

## Alternatives for better results

- Ask Skatteverket for the Swedish treatment and a US expat professional for the US treatment when the same item falls between the systems. Give both the same income map.
- Keep Swedish filing and US filing as separate submissions with one shared evidence ledger. This avoids forcing one return to mirror the other.
- Use the dry run to learn which Swedish documents actually drive the US return. Collect only those documents early in later years, while keeping the full account inventory.
