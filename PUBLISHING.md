# Publishing checklist

Nothing personal goes in this repository. Ever.

Before any public release, and before every later push:

- [ ] Confirm the repository contains only generic skills, templates, scripts and synthetic examples.
- [ ] Confirm no real taxpayer names, addresses, employers, account details, amounts, dates, workday records, filing decisions or document excerpts appear anywhere, including evals, issues, commit messages and git history.
- [ ] Confirm examples are invented and do not mirror an identifiable person's facts closely enough to recognise them.
- [ ] Run a secret and personal-data scan over the full tree and history.
- [ ] Confirm private tax workspaces, downloads and intake folders are outside the repository and covered by ignore rules if a parent folder is ever versioned.
- [ ] Review the diff manually before pushing. A scan is a backstop, not a substitute for reading it.

If personal data is found, stop. Do not push and then delete it in a later commit; remove it from history first or start from a clean repository.
