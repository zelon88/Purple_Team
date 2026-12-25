# DR-Prlimit

**ID:** DR-Prlimit
**Dependency:** Prlimit
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 2

**Use:** Holds a conversion to its limits, & with mount & unshare builds a sandbox where bubblewrap is older than 0.7.0, as canon v5.1.7 & v5.2.1 run them.
**Approved:** 12/25/2026, by the Owner: [#139](https://github.com/zelon88/Purple_Team/pull/139), for HRProprietary v5.1.7 & v5.2.1, HRConvert2 v4.4.9 & HRProtect v1.0.1
**Expires:** 01/01/2028
**Facts from:** HRProprietary v5.2.1's final, `93ec4c4`, tree `3d42dcb3f49d`, & v5.1.7, `457427e`, tree `2b193d718aba`, which give the same

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Application | AUDITED | – | 12/25/2026, on v5.1.7, `457427e`, & v5.2.1's final, `93ec4c4`. Each one's limitCommand() & sandboxMountLauncher(), lifted unchanged, ran with Ubuntu 24.04's 2.39.3-9ubuntu6.7, for the web server's account & for root, on a host & in a container. A command was held to its type's memory as a data limit where no resource scope can be made, & to an address space limit where its profile asks, soft & hard alike, & nothing beneath raised either. With Ubuntu 22.04's bubblewrap 0.6.1 every sandbox was built inside unshare's & mount's tmpfs of that size: on a host by both, & in a container by v5.2.1, which shares its /proc. Ubuntu 22.04's 2.37.2-4ubuntu3.6 did the same, run apart. |
| HRConvert2 | Application | AUDITED | – | 12/25/2026, on v4.4.9, `61c7304`. Its limitCommand() & sandboxMountLauncher() are canon v5.1.7's but for their labels, & its own ran as canon's did, on 0.9.0 & 0.6.1. |
| HRProtect | Application | AUDITED | – | 12/25/2026, on v1.0.1, `3cf56df`, & v1.1.0's candidate 9, `164dece`. Each Engine is canon v5.1.7's but for its labels, & its limitCommand() & sandboxMountLauncher() are canon's byte for byte. As shipped neither runs prlimit for a scanner, because `--Enable Per Conversion Limits--` is FALSE & no profile asks an address space limit, & each runs unshare & mount only where bubblewrap is older than 0.7.0. v1.0.1 has root run them, & with bubblewrap older than 0.7.0 unshare & mount map root to itself: its own functions ran so with its clamav & scancore profiles, & a scanner could not raise its limit. v1.1.0 has its scanners' account run them, as the web server's account runs canon's. With limits on, the account ran `nice -n 10 prlimit --data=2147483648` before each sandbox, on 0.9.0, the tool was held to 2 GiB, soft & hard alike, & a process the account ran under a limit could not raise it. unshare & mount were not run as the account. |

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
    Approved on                                   12/25/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the distribution ships util-linux, for three of its programs, each run with arguments the Engine
                                                  writes itself, as canon v5.1.7 & v5.2.1 run them, & as HRConvert2 v4.4.9 & HRProtect v1.0.1 run them, which
                                                  is as v5.1.7 does: prlimit, & where bubblewrap is older than 0.7.0 mount & unshare. Nothing a user names is
                                                  read by them: it comes after theirs, as arguments of the sandbox's own command. prlimit sets the soft & the
                                                  hard limit alike, so nothing beneath it can raise either, a tool in a sandbox root built included. It holds
                                                  each process to the whole figure, & where no resource scope can be made, as in a container, it is the only
                                                  ceiling on a conversion's memory. mount is installed setuid, & is run only in a user namespace unshare has
                                                  made, where that gives it nothing. In v5.2.1 mount & unshare also run in a container, where a sandbox shares
                                                  the container's /proc & bubblewrap is older than 0.7.0. Another of util-linux's programs, or one of these
                                                  with an argument a user supplies, needs a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. Each does one small thing the kernel offers an ordinary account, & nothing here gives one a privilege.
    1b Recent CVEs, issues or exploits            None is open in what is run here. 2026's flaws in mount let a local user gain through its setuid bit or a
                                                  line of /etc/fstab, & neither is used: mount runs as the root of a user namespace unshare made, where its
                                                  setuid bit counts for nothing, & no fstab line is read. On 12/25/2026 Ubuntu has yet to judge CVE-2026-78409
                                                  & CVE-2026-78410, both of them in such mounts. CVE-2026-78408 is nsenter's --join-cgroup, which nothing here
                                                  runs, & Ubuntu counts no release but 26.04 affected. Debian 12's 2.38.1-5+deb12u4 has fixed all three, &
                                                  still lists CVE-2026-3184, in login, & CVE-2025-14104 & CVE-2022-0563, in chfn & chsh.
    1c Development activity & breakage risk       Active, with 2.42.4 the newest, & every option used here is years old.
    1d What it needs to function                  prlimit needs nothing. unshare needs unprivileged user namespaces, which a kernel or a container may refuse,
                                                  & runs /bin/sh, which runs mount & then becomes bubblewrap. No network & no file.
    1e Can it be sandboxed or isolated            No. They run outside the sandbox, because they build it & limit it. They read nothing a stranger supplied.
    1f Security options & hardened configuration  prlimit sets the soft & the hard limit alike, so nothing beneath it can raise it again: tried by a tool in
                                                  sandboxes the web server's account & root built, & refused each time. A data limit counts what each process
                                                  has allocated to write to, so a tool that starts more processes has the figure in each. In the sandbox mount
                                                  & unshare help build, bubblewrap drops every capability, & runs the tool as the account that asked, or as
                                                  the Engine's own account where the sandbox shares /proc.
    1g Could another dependency do this better    Perhaps systemd's resource scopes, which the Engine uses where it can make one, & which hold a conversion's
                                                  processes together. prlimit is for where it cannot, which is every container.
    1h Origin & supply chain risk                 The util-linux project at kernel.org, from each distribution's signed archive.
    1i Dependency traps for existing installs     None. Every Debian & Ubuntu has it already. Where prlimit is missing, conversions run without its limits & a
                                                  warning says so.
    2a System package versus a source build       The system's: 2.39.3-9ubuntu6.7 on Ubuntu 24.04, 2.37.2-4ubuntu3.6 on Ubuntu 22.04 & 2.38.1-5+deb12u4 on
                                                  Debian 12.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       The manifest names no floor. 2.37.2, from Ubuntu 22.04, & 2.39.3 did what is asked of them, & the second
                                                  route was run with Ubuntu 22.04's bubblewrap 0.6.1, on a host & in a container.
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
| 1 | 12/22/2026 | 01/01/2028 | `cd852d1f3cd3c4fa` | RETIRED 12/25/2026, replaced by approval 2 |
| 2 | 12/25/2026 | 01/01/2028 | `32987c7f70fee237` | CURRENT |
