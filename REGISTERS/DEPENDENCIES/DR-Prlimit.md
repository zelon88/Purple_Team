# DR-Prlimit

**ID:** DR-Prlimit
**Dependency:** Prlimit
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Holds a conversion to its limits, & with mount & unshare builds a sandbox where bubblewrap is older than 0.7.0.
**Approved:** 12/22/2026, by the Owner: [#109](https://github.com/zelon88/Purple_Team/pull/109), for HRConvert2 v4.4.9 & HRProprietary v5.1.7
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 10, tree `fae6ea2a3cf0`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Application | AUDITED | – | 12/22/2026, on v5.1.7's candidate 11, tree `68607fdebe7e`. Its entry & the functions that use it are HRConvert2's, & the same runs gave the same results. |
| HRConvert2 | Application | AUDITED | – | 12/22/2026, on v4.4.9's candidate 10, tree `fae6ea2a3cf0`. A command that asked for less than its type's limit was given it, & one that asked for more was refused, under three profiles. All 26 profiles' sandboxes were built by the second route, on 0.6.1. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Engine/depends.php
    Binary                                        prlimit
    Programs                                      mount, unshare
    Install type                                  system
    Package                                       util-linux
    Minimum version                               -
    License                                       GPL-2.0-or-later
    Source                                        https://github.com/util-linux/util-linux
    Maximum version                               -
    Build                                         -
    Build files                                   -
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the distribution ships util-linux, for three of its programs, each run with arguments the Engine
                                                  writes itself: prlimit, & where bubblewrap is older than 0.7.0 mount & unshare. Nothing a user names is read
                                                  by them: it comes after theirs, as arguments of the sandbox's own command. mount is installed setuid, & is
                                                  run only in a user namespace unshare has made, where that gives it nothing. Another of util-linux's
                                                  programs, or one of these with an argument a user supplies, needs a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. Each does one small thing the kernel offers an ordinary account, & nothing here gives one a privilege.
    1b Recent CVEs, issues or exploits            None is open in what is run here. 2026's flaws in mount let a local user gain through its setuid bit or a
                                                  line of /etc/fstab, & neither is used. Ubuntu 24.04's 2.39.3-9ubuntu6.7 & Debian 12's 2.38.1-5+deb12u4 have
                                                  fixed them, but for CVE-2026-78410, which Ubuntu has yet to judge. Debian still lists CVE-2026-3184, in
                                                  login, & CVE-2025-14104 & CVE-2022-0563, in chfn & chsh.
    1c Development activity & breakage risk       Active, with 2.42.4 the newest, & every option used here is years old.
    1d What it needs to function                  prlimit needs nothing. unshare needs unprivileged user namespaces, which a kernel may refuse, & runs
                                                  /bin/sh, which runs mount & then becomes bubblewrap. No network & no file.
    1e Can it be sandboxed or isolated            No. They run outside the sandbox, because they build it & limit it. They read nothing a stranger supplied.
    1f Security options & hardened configuration  prlimit sets the soft & the hard limit alike, so nothing beneath it can raise it again: tried, & refused. In
                                                  the sandbox mount & unshare help build, bubblewrap drops every capability & runs the tool as the account
                                                  that asked.
    1g Could another dependency do this better    Perhaps systemd's resource scopes, which the Engine uses where it can make one. prlimit is for where it
                                                  cannot.
    1h Origin & supply chain risk                 The util-linux project at kernel.org, from each distribution's signed archive.
    1i Dependency traps for existing installs     None. Every Debian & Ubuntu has it already. Where prlimit is missing, conversions run without its limits & a
                                                  warning says so.
    2a System package versus a source build       The system's: 2.39.3-9ubuntu6.7 on Ubuntu 24.04 & 2.38.1-5+deb12u4 on Debian 12.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       The manifest names no floor. 2.37.2, from Ubuntu 22.04, & 2.39.3 did what is asked of them, & the second
                                                  route was run on Ubuntu 22.04 with its own bubblewrap 0.6.1.
    2d Licensing implications of the build        GPL-2.0 or later. Each is run as a program & never linked.
    3a Distribution method                        Part of the system. The application installs none of it.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      It is there already, from the packages util-linux & mount.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/22/2026 | 01/01/2028 | `cd852d1f3cd3c4fa` | CURRENT |
