# ASP-0004 Run this repository's checks without anyone remembering to

**ID:** ASP-0004
**Status:** DONE
**Product:** Purple_Team
**Answers:** Policy: a control that depends on someone remembering it is not a control.

Today the checks in `TOOLS/` run when someone runs them. Options:

1. A git pre-commit hook. No third party, but it lives on one machine & is easy to skip.
2. A GitHub Actions workflow on every push. Always runs & is visible to the public, but it runs third-party actions on GitHub's machines. That touches the products' "no third party connections" rule, which this repository is not bound by but may want to honour.
3. A scheduled Purple Team session that clones every product repository & runs `drift_check.py`, reporting drift as it appears.

The Owner decides.

2026-12-09, MN-0002. Built: `.github/workflows/checks.yml`, with no third party action.

2026-12-23, recorded by the Quality Manager. Since then the same workflow also holds records to their identity, the dependency register to its rules & each release to Docker Hub.
