# DR-Account-Tools

**ID:** DR-Account-Tools
**Dependency:** Account Tools
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Makes the system account HRProtect's scanners run as, & takes it away again, as root.
**Approved:** 12/25/2026, by the Owner: [#PRNUM](https://github.com/zelon88/Purple_Team/pull/PRNUM), for HRProtect v1.1.0
**Expires:** 01/01/2028
**Facts from:** HRProtect v1.1.0's candidate 9, `164dece`, tree `be1ab259aa97`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProtect | Application | AUDITED | – | 12/25/2026, on v1.1.0's candidate 9, installed by its own -fp in HRProtect's contained runner, with a copy of /etc in memory. -fp made `hrprotect` with passwd 1:4.13+dfsg1-4ubuntu3.4: a system account in a group of its own, its comment HRProtect scanners, home /nonexistent, shell /usr/sbin/nologin & password locked, with no subordinate range. `--app-scan-account --remove -y` took both away with userdel, & left an account of that name made by hand, without the comment. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        useradd
    Programs                                      userdel
    Install type                                  system
    Package                                       passwd
    Minimum version                               -
    License                                       BSD-3-Clause
    Source                                        https://github.com/shadow-maint/shadow
    Maximum version                               -
    Build                                         -
    Build files                                   -
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/25/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the distribution ships shadow's useradd & userdel, in the package passwd, run by root with
                                                  arguments HRProtect writes itself, as v1.1.0 runs them. -fp runs useradd --system --user-group
                                                  --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin --comment 'HRProtect scanners' & the
                                                  name, where the account is missing & the repair is not unattended. --app-scan-account --remove runs userdel
                                                  & the name, only for an account whose comment is that one, & only once the administrator says yes or gives
                                                  -y. The name is the one config.php gives, held to ^[a-z_][a-z0-9_-]{0,31}$, so it never begins with a dash,
                                                  & escaped. Each program is found by locateDependency(), run only where it & every folder above it are root's
                                                  alone, & ended after a minute. Another of shadow's programs, another option, or a name a user supplies needs
                                                  a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. They are the system's own tools for its accounts, & HRProtect hands them nothing a user wrote.
    1b Recent CVEs, issues or exploits            CVE-2026-150246, published 12/15/2026, let a name that was really --prefix= & a folder make usermod, run as
                                                  root by a service such as AccountsService, read & write the account files beneath a folder a user controls.
                                                  HRProtect hands useradd & userdel no name that can begin with a dash, & no --prefix. Ubuntu 24.04's
                                                  1:4.13+dfsg1-4ubuntu3.4, which ran here, & Debian 12's 1:4.13.1+dfsg1-0+deb12u1 carry the fix.
                                                  CVE-2024-56433, the subordinate ranges a new account is given, does not reach a system account, which is
                                                  given none.
    1c Development activity & breakage risk       Maintained, with releases for every supported line in December 2026. Every option used is years old.
    1d What it needs to function                  Root, & the account files in /etc, which it edits under their own locks. No network.
    1e Can it be sandboxed or isolated            No. Adding or removing an account is what a sandbox exists to forbid, so each runs outside one, with fixed
                                                  arguments.
    1f Security options & hardened configuration  --system gives the account a number below the ordinary accounts' & no subordinate range, & useradd leaves
                                                  its password locked. --no-create-home & /nonexistent give it no home, /usr/sbin/nologin no shell, &
                                                  --user-group a group of its own. HRProtect judges nothing as an account that is root, or the web server's
                                                  account, or of either one's group, & removes only one with its own comment.
    1g Could another dependency do this better    No. It is the system's own tool. An administrator may make the account by hand instead, & HRProtect uses it
                                                  as it is.
    1h Origin & supply chain risk                 The shadow-maint project on GitHub, from each distribution's signed archive.
    1i Dependency traps for existing installs     It adds one system account & its group to /etc/passwd, /etc/group, /etc/shadow & /etc/gshadow, & --remove
                                                  takes both away. A host whose accounts come from a directory gets a local one.
    2a System package versus a source build       The system's, which every Debian & Ubuntu has: 1:4.13+dfsg1-4ubuntu3.4 on Ubuntu 24.04, & on Debian 12
                                                  1:4.13.1+dfsg1-0+deb12u1 from its security archive.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       The manifest names no floor. 4.13 is on both reference platforms, & every option used is older.
    2d Licensing implications of the build        BSD-3-Clause. They are run as programs & never linked.
    3a Distribution method                        Part of the system. HRProtect installs none of it.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      It is there already, from the package passwd. -fp asks only whether useradd answers --help.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/25/2026 | 01/01/2028 | `dd6021fb6bbc4e50` | CURRENT |
