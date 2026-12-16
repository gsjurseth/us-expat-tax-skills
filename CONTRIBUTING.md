# Contributing

- Synthetic examples only. Never include real taxpayer names, identifiers,
  employers, account details, amounts, dates, workday records, screenshots or
  document excerpts in code, docs, evals, issues, pull requests or commit
  messages. If personal data lands anywhere, stop and follow SECURITY.md.
- Every tax-law change needs a primary source: statute, regulation, treaty
  article, or an IRS, FinCEN or Skatteverket page, with the tax year it
  applies to. Secondary commentary can motivate a change, not justify it.
- New rules need a synthetic eval case, with structured inputs and expected
  numbers where the rule is arithmetic.
- Keep the generic core country-neutral. Country specifics belong in an
  overlay. Keep old tax-year rules reproducible instead of silently
  updating them.
- Run the tests and the personal-data scan before pushing, and read the
  full diff yourself. A scan is a backstop, not a substitute.
