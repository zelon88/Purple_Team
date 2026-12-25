# DR-Journalctl

**ID:** DR-Journalctl
**Dependency:** Journalctl
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Reads the journal for HRProtect's Sign In & Port Scan sensors, as root.
**Approved:** 12/25/2026, by the Owner: [#PRNUM](https://github.com/zelon88/Purple_Team/pull/PRNUM), for HRProtect v1.1.0
**Expires:** 01/01/2028
**Facts from:** HRProtect v1.1.0's candidate 9, `164dece`, tree `be1ab259aa97`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProtect | Application | AUDITED | – | 12/25/2026, on candidate 9, in the same runner, with a journal that systemd-journal-remote 255 wrote: sign ins, a firewall's refusals, & the same kinds of line from an account that was not root. `--app-watch signins` & `--app-watch portscans` had root start journalctl 255.4-1ubuntu8.19 as the approval says, from / with three variables, & the scanners' account kept 4 events & 1. It believed nothing the other account wrote, & the next pass began at the cursor the account handed back. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        journalctl
    Programs                                      -
    Install type                                  system
    Package                                       systemd
    Minimum version                               -
    License                                       LGPL-2.1-or-later
    Source                                        https://github.com/systemd/systemd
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
    Notes or Conditions                           Approved as the distribution ships systemd's journalctl, which root runs for the watch with arguments
                                                  HRProtect writes itself, as v1.1.0 runs it: --no-pager --quiet --output=json, seven output fields,
                                                  --facility=auth,authpriv for the Sign In Sensor or --facility=kern for the Port Scan Sensor, &
                                                  --after-cursor= or --since=. The cursor is the one the scanners' account said the last pass reached, held to
                                                  ^[A-Za-z0-9=;:_.+/-]{1,400}$, & is one argument. It is started without a shell, from /, with HOME, LANG &
                                                  PATH alone & nothing to read, & reads the journal of the machine it runs on, only where it & every folder
                                                  above it are root's alone, /run/systemd/journal is there & a journal file has been written. Root reads no
                                                  more of what it prints than the watch's limit, ends it after a minute, & understands none of it: the
                                                  scanners' account parses it, outside any sandbox. Another option, another journal or file, or an argument a
                                                  user writes needs a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. It reads the journal & prints it as JSON, & nothing HRProtect hands it is a user's but a cursor held to
                                                  the form of one.
    1b Recent CVEs, issues or exploits            None is in journalctl itself. 2026's flaws in systemd are elsewhere: in homed & oomd, CVE-2026-16742 &
                                                  CVE-2026-15059, which Debian 12's 252.39-1~deb12u2 still has, in PID 1 from 257, CVE-2026-29111, & in
                                                  journald's ForwardToWall in 259, CVE-2026-40228. HRProtect uses none of them. CVE-2023-26604, a pager root
                                                  could be left in, was fixed in 247, & --no-pager & a pipe keep any pager away.
    1c Development activity & breakage risk       Very active. Every option used is years old, & the fields --output=json prints are stable.
    1d What it needs to function                  The journal files under /var/log/journal or /run/log/journal, which only root & the groups adm &
                                                  systemd-journal may read. No network.
    1e Can it be sandboxed or isolated            No. Root runs it outside any sandbox, because only root & two groups may open the journal, & hands what it
                                                  prints to the scanners' account unread.
    1f Security options & hardened configuration  --no-pager & a pipe, so no pager. --output-fields names the seven fields the sensors read, two of which,
                                                  _UID & _TRANSPORT, journald writes itself & no program writing to it can set. A byte limit & a minute.
    1g Could another dependency do this better    No. Where no journal is kept the sensors read a log, which carries neither _UID nor _TRANSPORT, so they can
                                                  believe less of it.
    1h Origin & supply chain risk                 The systemd project, from each distribution's signed archive.
    1i Dependency traps for existing installs     None. It comes with systemd on every Debian & Ubuntu that runs it.
    2a System package versus a source build       The system's: 255.4-1ubuntu8.19 on Ubuntu 24.04 & 252.39-1~deb12u2 on Debian 12.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       The manifest names no floor. --output-fields came in systemd 236, & --after-cursor long before, so both
                                                  reference platforms have them.
    2d Licensing implications of the build        LGPL-2.1-or-later. It is run as a program & never linked.
    3a Distribution method                        Part of the system. HRProtect installs none of it.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      It is there already, from the package systemd.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/25/2026 | 01/01/2028 | `deb3983c5646a26d` | CURRENT |
