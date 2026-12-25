# WO-0025 In a container, HRProtect & HRCloud3 sandbox, or say that they do not

**ID:** WO-0025
**Status:** READY
**For:** HRProtect & HRCloud3
**Size:** Small
**Waits for:** nothing. Canon v5.2.1's final has the sandbox in a container, & each product takes what it needs of it into its own copy.
**Answers:** [NCR-0086](../RECORDS/NCR/NCR-0086.md)
**Opened:** 2026-12-25

## Why

In a Docker container, every released version builds no sandbox, & says otherwise. Canon builds one from v5.2.1, by [WO-0024](WO-0024_CANON_AFTER_V518.md) part 1 item 6, & HRConvert2 from v4.5.0, by [WO-0022](WO-0022_HRCONVERT2_NEXT.md) B2. HRProtect & HRCloud3 have no order for it. Each ships `$RequireSandboxOnDocker = FALSE;`, so in a container it runs what it cannot sandbox, & no document says so.

## What to build

| | What | For |
| :---: | :--- | :--- |
| 1 | **In a container, a scanner runs sandboxed, or the scan is refused & said.** HRProtect's scanners run as root, so a scan with no sandbox is the worst of NCR-0086. Take canon v5.2.1's sandbox in a container, or ship `$RequireSandboxOnDocker = TRUE;`, as the chat chooses. Either way `-v` says which | HRProtect, on Fable 5.2 or later |
| 2 | **HRCloud3 says what it does in a container.** It runs no converter. Say what it sandboxes there, if anything, & take canon v5.2.1's sandbox with its next canon sync, [WO-0023](WO-0023_HRCLOUD3_NEXT.md) item 1 | HRCloud3 |
| 3 | **What each says of Docker is so:** the README, `config.php`'s comment on the setting, the installation instructions & `-v`. HRProtect's README says today that its scanners are sandboxed | Both |

## Tests, including the ones that must fail

- **Item 1:** in a container started as the documents then say, a scan is sandboxed, or refused with a reason the user is told, & never run as root without a sandbox. It fails on HRProtect v1.0.1.
- **Item 3:** every line that names Docker is read against what a container did.

## Done means

Each product's released version sandboxes in a container or says that it does not, & NCR-0086 has each part closed.

2026-12-25, recorded by the Quality Manager. **HRProtect v1.1.0 takes the small half,** by the Owner's word at 1:59 PM, [MN-0020](../MEETINGS/MN-0020.md): `$RequireSandboxOnDocker = TRUE;` & what it says of a container, items 1 & 3. Taking canon's sandbox in a container is HRProtect's version after.
