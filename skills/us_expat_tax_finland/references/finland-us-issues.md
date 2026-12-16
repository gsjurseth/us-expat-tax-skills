# Finland and US Tax Issue Guide

This guide lists questions to investigate. It is not a statement that every item applies to every taxpayer, and year-specific rates or deadlines must be verified for the tax year.

## Documents and labels

- `Esitäytetty veroilmoitus`: pre-completed Finnish individual income tax return.
- `Verotuspäätös`: final tax assessment notice showing assessed taxes, refund (`veronpalautus`) or back tax (`jäännösvero`).
- `Verokortti`: tax card setting withholding rates.
- `Tulorekisteriote`: Incomes Register extract of reported wages, benefits and withholding.
- `Palkkalaskelma`: employer payslip or payroll summary.
- `Vuositiliote` / `vuosi-ilmoitus`: annual statement from a bank, broker, insurer or fund provider.
- `Osakesäästötili` (OST): Finnish equity savings account with Finnish tax deferral until withdrawal.
- `Säästöhenkivakuutus`: savings or unit-linked life insurance wrapper.
- `Kapitalisaatiosopimus`: capitalization contract / investment bond wrapper without an insured life.
- `PS-tili` (`pitkäaikaissäästämistili`) and `vapaaehtoinen eläkevakuutus`: voluntary long-term savings and private pension wrappers.
- `Työeläkeote`: statutory earnings-related pension record (`TyEL` for employees, `YEL` for self-employed).
- `Kansaneläke`: Finnish national pension administered by Kela.
- `Lisäeläke`: supplementary employer occupational pension.
- `Asunto-osakeyhtiö`: Finnish housing company (apartments are commonly held as shares rather than direct real property).

Keep the Finnish label in the evidence ledger, add an English translation and then classify the item under US rules.

## Finnish tax year, deadlines and creditability

Finland uses the calendar tax year (January 1 to December 31). Pre-completed returns are issued in spring with individual spring filing deadlines assigned in OmaVero, and final assessments complete later in the same calendar year (typically summer through autumn; verify current-year dates). Because final refunds or back taxes can settle late in the following year or later, track cash-basis versus accrual-basis Form 1116 elections carefully and check IRC 905(c) if a later refund or reassessment changes the tax paid.

Separate at least these amounts from the `verotuspäätös` and payroll records:

- State earned income tax (`valtion ansiotulovero`, progressive).
- Municipal income tax (`kunnallisvero`).
- Capital income tax (`pääomatulovero`, progressive brackets; verify current-year rates and thresholds).
- Withholding tax on dividends or other income.
- Employee social contributions: `TyEL` pension contribution, unemployment insurance (`työttömyysvakuutusmaksu`), and healthcare and daily allowance contributions (`sairausvakuutuksen sairaanhoitomaksu` and `päivärahamaksu`).
- Self-employed `YEL` pension contributions.
- Church tax (`kirkollisvero`) for church members.
- Public broadcasting tax (`Yle-vero`).
- Real estate tax (`kiinteistövero`), transfer tax (`varainsiirtovero`), tax increases (`veronkorotus`) and late interest (`viivästyskorko`).

Creditability traps on the `verotuspäätös`:

- Do not claim the full amount withheld on a `tulorekisteriote` or the total shown on a `verotuspäätös` without stripping out noncreditable items.
- Social security charges (`TyEL`, `YEL`, unemployment, healthcare and daily allowance contributions) are never creditable income taxes on Form 1116.
- Property tax, transfer tax, penalties and interest are not creditable income taxes. `Kirkollisvero` (church tax) creditability is unsettled (no clear IRS authority, membership avoidable) and `Yle-vero` is a dedicated broadcasting levy — claim neither on Form 1116 routinely; escalate if material.
- Finnish tax credits such as `työtulovähennys` (earned income credit) and `kotitalousvähennys` (domestic help credit) reduce net Finnish tax; only net creditable tax after reductions can be claimed.
- Remember that foreign tax credits do not offset the 3.8 percent US Net Investment Income Tax (NIIT).

## Account wrappers and investment funds

Finnish tax deferral or exemption does not remove US current-year taxation.

`Osakesäästötili` (OST):

- Finland defers tax on dividends and capital gains inside an OST until funds are withdrawn. An OST holds listed shares only (no funds/ETFs), one per person, EUR 100,000 cash deposit cap since 2024 (verify current year); the 15 percent tax-free portion of listed-company dividends outside an OST does not apply inside it, losses are generally deductible only on closing, and foreign withholding tax inside an OST generally cannot be credited in Finland.
- For US purposes, dividends and realized gains inside the OST are generally reportable each year as earned or realized.
- Because a stock sale inside an OST incurs 0 percent current Finnish tax on the gain, it fails the IRC 865(g)(2) 10 percent test and is US-source unless treaty resourcing applies.
- When funds are later withdrawn from the OST and taxed by Finland, mismatch in timing and income character can create uncreditable foreign tax unless planned carefully.

Ordinary brokerage sales and `hankintameno-olettama`:

- Ordinary Finnish sales taxed under `pääomatulovero` often pass the IRC 865(g)(2) 10 percent test, making the gain foreign-source.
- Check the 10 percent test per sale. Finland allows a deemed acquisition cost (`hankintameno-olettama`; verify current-year percentages and holding periods) that can reduce the Finnish EUR gain well below the US USD gain, and currency swings or capital loss offsets can also push Finnish tax below 10 percent of the US gain.

`Säästöhenkivakuutus`, `kapitalisaatiosopimus`, `PS-tili` and funds:

- `Säästöhenkivakuutus` rarely satisfies IRC 7702 life insurance rules, and `kapitalisaatiosopimus` has no life insurance element at all. Escalate for IRC 7702(g) annual ordinary income rules, investor-control analysis, the 1 percent foreign insurance excise tax on Form 720 (IRC 4371) unless treaty-exempted, and PFIC look-through.
- `Sijoitusrahasto` funds and European UCITS ETFs are typically PFICs (Form 8621). Accumulating share classes (`kasvuosuus`) defer Finnish tax until sale while creating annual US PFIC reporting and potential excess-distribution penalties.
- `PS-tili` and `vapaaehtoinen eläkevakuutus` are not US-qualified retirement plans; check current income inclusion, PFICs and potential Form 3520 or 3520-A reporting. Escalate.

## Pensions and social security

Classify each pension separately before applying the US-Finland treaty:

- `Kansaneläke` (national pension) and other Kela social benefits.
- Statutory earnings-related pension (`TyEL`, `YEL`, public-sector plans): mandatory under Finnish law, yet funded and administered through pension insurers. Escalate whether benefits fall under the treaty's public social security carve-out from the saving clause or under general pension rules, and verify the consolidated treaty text and protocol.
- Supplementary employer pension (`lisäeläke`): verify whether employer contributions or vested account balances trigger IRC 402(b) current US taxation or Form 3520 / 3520-A reporting. Escalate.
- Private voluntary pension (`vapaaehtoinen eläkevakuutus`) and `PS-tili`.
- Government service pensions (separate treaty article; verify text and citizenship rules).
- US Social Security, IRA, 401(k) or other US retirement accounts.

Self-employment and totalization:

- The United States and Finland have a Totalization Agreement. A US citizen self-employed in Finland (for example, through a `toiminimi`) remains subject to US self-employment tax on Schedule SE unless a certificate of coverage is obtained from Eläketurvakeskus (ETK).
- `YEL` and other Finnish social contributions are not creditable on Form 1116.

## Exit rules, wealth tax and special regimes

- Wealth tax: Finland abolished its general net wealth tax (verify current-year law; no general annual wealth tax applies currently).
- Three-year rule (`kolmen vuoden sääntö`): a Finnish citizen (including a dual US-Finnish citizen) who moves abroad generally remains fully tax resident in Finland for the move year and the next three calendar years unless they prove no essential ties remain. Check treaty tie-breaker rules carefully if dual residency arises, and escalate before claiming a treaty tie-breaker position.
- Exit tax: Finland has no general individual exit tax as of drafting — the 2022 `arvonnousuvero` proposal was not enacted — though specific deferred-gain rules (such as certain share exchanges) can apply on emigration and corporate exit tax exists. Verify current-year legislation before a departure, since proposals recur.
- Key Employee Regime (`avainhenkilölaki`): qualifying specialists arriving in Finland may elect flat tax at source on Finnish employment income (32 percent through 2025, 25 percent from 1 January 2026; at least EUR 5,800/month cash salary, up to 84 months, 60 for returning Finnish citizens from 2026 — verify current-year rules with Verohallinto). The source tax replaces income tax and health insurance contribution on that salary; test how it interacts with US worldwide reporting, FEIE versus FTC, totalization and treaty residency.
- Owning a Finnish osakeyhtiö (Oy) is an escalation item: CFC/Form 5471 and GILTI analysis, and Finland's partially tax-exempt unlisted-company dividends (and 85 percent taxable listed-company dividends) do not reduce the US-taxable gross dividend.

## Equity compensation and US workdays

For RSUs, stock options, ESPP, share issues and bonuses:

- Record grant, vest, exercise, subscription and sale dates.
- Record the employer entity, payroll country and whether Finnish special rules for listed or unlisted share awards apply (verify current-year rules).
- Split compensation by workdays in Finland, each US state and third countries over the relevant earning period.
- Reconcile Finnish withholding, US federal and state withholding, social charges and any tax equalisation.
- Track cost basis in EUR and USD after vest or exercise so taxed compensation is not taxed again on sale.

US workdays can create US-source compensation and US state tax exposure even for a full-year Finnish resident.

## Property and housing

- Separate a personal home, shares in a Finnish housing company (`asunto-osakeyhtiö`), rental property and summer cottage (`kesämökki`).
- For `asunto-osakeyhtiö` flats, separate monthly maintenance charges (`hoitovastike`) from capital/loan charges (`rahoitusvastike`) and check whether the shareholder's allocable share of housing company debt (`yhtiölaina`) affects US basis, rental deductions or currency calculations.
- Record mortgage interest, rental income, expenses, US depreciation and sale proceeds in both EUR and USD.
- Check IRC 988 on a EUR mortgage: repaying or refinancing when the EUR has weakened against the USD can create ordinary foreign-currency gain that the IRC 121 home-sale exclusion does not shield, while a currency loss on a personal mortgage is nondeductible.
- Compare Finland's own-home capital gains exemption (generally requiring continuous ownership and residence for a statutory period; verify current-year rules) against US IRC 121 limits, currency gains and any depreciation recapture.
- Do not treat Finnish real estate tax (`kiinteistövero`) or transfer tax (`varainsiirtovero`) as creditable income taxes.

## Account reporting

Build one account inventory and then apply each reporting regime:

- FBAR (FinCEN Form 114): foreign financial accounts, maximum balance, joint ownership and signature authority. Include Finnish bank accounts, brokerage accounts, `osakesäästötili`, `PS-tili`, `säästöhenkivakuutus` and `kapitalisaatiosopimus`. Pure-crypto foreign accounts have been excluded under FinCEN Notice 2020-2, while hybrid fiat or securities accounts are not; general statutory `kansaneläke` or pay-as-you-go `TyEL` pension rights without an individual financial account are generally not FBAR accounts (verify for the year).
- Form 8938: specified foreign financial assets. The higher thresholds for taxpayers living abroad require meeting the IRC 911(d)(1) bona fide residence or physical presence test, not merely holding a Finnish address.
- Schedule B: foreign account and foreign trust questions.
- OmaVero / Finnish statements: accounts and income reported to Verohallinto.

Explain differences between lists. An account or contract can belong on Form 8938 without being an FBAR account, or on the FBAR without triggering Form 8938.

## Small balance due investigation

Work through this order:

1. Rebuild total US tax before credits, including NIIT and self-employment tax.
2. Identify US-source and foreign-source income by FTC category.
3. Test FEIE eligibility and the effect on the foreign tax credit limit.
4. Split Finnish tax into creditable income taxes and noncreditable levies or social charges.
5. Check treaty resourcing for Finnish tax on US-source income.
6. Check `osakesäästötili`, insurance wrapper, PFIC fund, pension and `hankintameno-olettama` sales that Finland deferred or taxed lightly relative to USD gain.
7. Check equity compensation sourcing and US workdays.
8. Check EUR mortgage IRC 988 gain, payment timing, `veronpalautus` refunds, exchange rates and estimated payments.
9. Separate US federal tax, US state tax, interest and penalties.

Only after that bridge is complete should the result be called unexpected.
