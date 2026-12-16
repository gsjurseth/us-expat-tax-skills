# Changelog

## Unreleased

- Initial research draft (version 0.2.0): generic US expat core skill,
  Sweden overlay and e-filing skill, with synthetic evals and a
  reconciliation script.
- Hardening pass after external review: generalised state-exposure and
  scope-of-assistance language, removed environment-specific paths,
  local pre-redaction requirement, reconciliation script flags one-sided
  omissions and checks currency conversion, corrected Form 1040 template
  labels, expanded tax correctness coverage (sourcing, credit limits,
  NIIT, spouse status, Swedish wrappers and pensions, totalization),
  adversarial and numeric eval cases, CI secret and personal-data
  scanning, contribution and security policies.
- Licence: Apache License 2.0.
- Website: GitHub Pages site in `docs/` with `llms.txt` for agent discovery.
