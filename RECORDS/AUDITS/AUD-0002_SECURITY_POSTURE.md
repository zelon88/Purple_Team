# AUD-0002 Security posture of the flagship repositories

**ID:** AUD-0002
**Status:** CLOSED
**Date:** 2026-12-07
**Auditor:** Purple Team
**Scope:** GitHub security settings, security policies & update channels of HRProprietary, HRConvert2, HRCloud3, HRProtect & ScanCore.

## Settings

| Repository | Default branch | Private reporting | Secret scanning | Push protection |
| :--- | :--- | :---: | :---: | :---: |
| HRProprietary | main | ✗ | ✓ | ✓ |
| HRConvert2 | master | ✓ | ✗ | ✗ |
| HRCloud3 | master | ✗ | ✗ | ✗ |
| HRProtect | main | ✗ | ✓ | ✓ |
| ScanCore | master | ✗ | ✗ | ✗ |

## Observations

1. **Private reporting is off on four repositories.** NCR-0005.
2. **Three repositories have no full security policy.** NCR-0003. Pull requests opened: HRProprietary #17, HRCloud3 #13, HRProtect #6.
3. **Secret scanning & push protection are off on HRConvert2, HRCloud3 & ScanCore.** Both are free for public repositories & stop a credential being pushed by mistake. Recommended on all five.
4. **Fixes reach Bleeding Edge before the default update channel.** `--Automatic Update Target Version--` defaults to `'latest'`, the newest tag, so a fix waits for the next tag. Risk R-009.
5. **Edge updates fetch a hard-coded `master` branch**, which HRProtect & HRProprietary lack. NCR-0004.
6. **Repository security advisories cannot be created from a Claude session.** The Owner creates them from text the Purple Team drafts privately.

## Recommendation

Every HonestRepair repository, at creation: private reporting on; secret scanning & push protection on; the `.github/SECURITY.md` pointer & the `Documentation/SECURITY.md` & `.txt` policy. ASP-0007.

## Follow-up, 2026-12-07

Private reporting & secret scanning are now on in all five repositories. Push protection is still off on HRConvert2, HRCloud3 & ScanCore. It blocks a push that carries a credential, where secret scanning only reports it afterwards. Owner action: **Settings → Code security → Push protection → Enable**.
