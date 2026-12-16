# US Expat Tax Skills

Agent skills for preparing and reconciling a US expatriate federal tax return and FBAR from source documents.

## Design

The package is split into layers so it can be reused and published without personal data:

1. `us_expat_tax` is the generic core. It covers intake, evidence ledgers, FEIE and Foreign Tax Credit modelling, FBAR and Form 8938 checks, dry-run reconciliation and filing review.
2. Country overlays add local documents and issues. `us_expat_tax_sweden` was the first overlay (Skatteverket documents, Swedish tax components, ISK and insurance wrappers, pensions, treaty questions, equity compensation sourcing). Draft overlays now also cover United Kingdom, Germany, France, Netherlands, Spain, Portugal, Italy, Ireland, Switzerland, Norway, Denmark, Finland; each is a first draft needing review by a qualified local adviser before reliance, and community corrections are welcome.
3. The taxpayer profile and documents stay outside the skills in a private workspace. Names, identifiers, account numbers, balances and filed returns must never be committed to the skill repository.

This separation matters because US rules, residence-country rules and personal facts change at different rates. A new country should normally mean a new overlay, not a fork of the core workflow.

## Intended use

- Build a document checklist and evidence ledger.
- Reconstruct a prior year return and compare it with software or preparer output.
- Explain why a balance is owed or refunded.
- Prepare data for expat tax software, FinCEN FBAR filing or a professional review.
- Keep an audit trail from every return amount back to a source document and exchange rate.

## Limits

These skills do not make an AI agent a licensed tax preparer. They do not provide legal or tax advice for a specific person. Tax law, treaty interpretation, thresholds and forms change. Verify the rules for the tax year in primary sources and use a qualified professional for material or uncertain positions.

The taxpayer remains responsible for reviewing, signing and submitting the return and FBAR.

## Privacy

Do not put Social Security numbers, personal identity numbers, full account numbers, passwords, BankID credentials or unredacted tax returns in issues, examples, tests or commits. Use synthetic data for tests.

## Prior art and design choices

Public prior art already includes expat and FBAR skills, country-pair tax navigators and accounting skill corpora. No published US-Sweden expat skill was found in the initial search on 2026-12-16. Useful patterns adopted here include verification metadata, explicit out-of-scope lists, staged intake, evidence ledgers, deterministic scripts, synthetic evaluations and a human review boundary.

For a public release, export portable Agent Skills versions with frontmatter and hyphenated names, keep the changelog, security policy and contribution rules requiring primary sources, and scan for secrets and personal data in CI. Keep old tax-year rules reproducible instead of silently updating them.

## Status

Research draft, version 0.2.0, verified_by pending. The Sweden overlay and dry-run workflow need validation against synthetic evals, real redacted cases and professional review before any public release. Licensed under the Apache License 2.0 (see LICENSE): permissive use, modification and commercial use, an explicit patent grant, attribution preservation, and a strong warranty and liability disclaimer.

## Repository layout

- `skills/us_expat_tax/` generic core; country overlays
  `skills/us_expat_tax_sweden/` plus draft overlays for United Kingdom, Germany, France, Netherlands, Spain, Portugal, Italy, Ireland, Switzerland, Norway, Denmark, Finland
  (`skills/us_expat_tax_<country>/`); `skills/us_expat_tax_efiling/`
  filing routes and submission packet.
- `tests/` deterministic tests for the reconciliation script.
- `DISCLAIMER.md`, `PUBLISHING.md`, `CONTRIBUTING.md`, `SECURITY.md` and
  `CHANGELOG.md` at the root govern use and contributions.

Never create working folders, filled templates or exports inside a cloned
copy of this repository. Keep personal tax work in a separate private
workspace. CI scans for secrets and personal-data patterns, but that is a
backstop, not a substitute for reading the diff.

## Website

The `docs/` folder is a GitHub Pages site (SEO metadata, JSON-LD and `llms.txt` for agent discovery). After creating the repository, enable Pages from the `/docs` folder on `main`, then replace the `gsjurseth` placeholders in `docs/` with the GitHub owner name.

## Support

This project is free and open source (Apache-2.0). If it saved you hours of document prep or reconciliation, you can support maintenance via [GitHub Sponsors](https://github.com/sponsors/gsjurseth) or [Ko-fi](https://ko-fi.com/gsjurseth).
