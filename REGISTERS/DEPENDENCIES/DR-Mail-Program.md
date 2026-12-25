# DR-Mail-Program

**ID:** DR-Mail-Program
**Dependency:** Mail Program
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Takes HRProtect's digest, as root, where an administrator names a recipient.
**Approved:** 12/25/2026, by the Owner: [#PRNUM](https://github.com/zelon88/Purple_Team/pull/PRNUM), for HRProtect v1.1.0
**Expires:** 01/01/2028
**Facts from:** HRProtect v1.1.0's candidate 9, `164dece`, tree `be1ab259aa97`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProtect | Application | AUDITED | – | 12/25/2026, on candidate 9, in the same runner, with --Digest Recipient-- set. `--app-digest send` had root hand Postfix 3.8.6-1ubuntu0.1's sendmail a digest of 7 findings as `sendmail -t -i`, with the one recipient in To:, the subject & the three fixed headers, & no From:, even with --Email Sender-- set, & Postfix queued it from root. Exim 4.97-4ubuntu4.10's took a digest of 1 finding the same way, from root, for the one recipient. Debian 12's were not run. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        sendmail
    Programs                                      -
    Install type                                  system
    Package                                       -
    Minimum version                               -
    License                                       That of the mail system this host has
    Source                                        The mail system this host has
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
    Notes or Conditions                           Approved for the sendmail command of Postfix or Exim, as the distribution's own archive provides it, which
                                                  PHP's mail() runs as root, as sendmail_path names it & with -t -i as PHP ships, where --Digest Recipient--
                                                  names an address, which none does as shipped. HRProtect hands it, through the Engine's sendEngineReport(),
                                                  one recipient held to the plain form of an address, a subject of at most 200 characters, three fixed headers
                                                  & at most 2000 lines of at most 990 characters, with every control character sent as a question mark, so
                                                  nothing a scan or a sensor read can add a header or a recipient. HRProtect names no sender: its contract
                                                  maps no account setting, --Email Sender-- among them, so the mail system names root. What the mail system
                                                  does with the email, & where it goes, is its administrator's. Another mail system, other arguments in
                                                  sendmail_path, a sender HRProtect names, or a recipient a user supplies needs a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. A mail system takes mail from every account of the host, & HRProtect hands it what root's
                                                  own cron jobs hand it.
    1b Recent CVEs, issues or exploits            Postfix before 3.8.16 can read a byte past a buffer, & crash, on an enhanced status code with no text after
                                                  it, CVE-2026-43964, which a policy server, a milter or an access table can give & SMTP cannot. Ubuntu
                                                  24.04's 3.8.6-1ubuntu0.1 fixed it in May 2026, & Debian 12 calls it minor & leaves it in 3.7.11-0+deb12u1.
                                                  Exim before 4.99.5 let a local user gain privilege through the name of a named queue, or a local part
                                                  expanded under force_command, CVE-2026-66140 & CVE-2026-66141, which Ubuntu 24.04 fixed in 4.97-4ubuntu4.7
                                                  in July 2026. HRProtect hands neither mail system anything that reaches these, & each is on the host whether
                                                  HRProtect is or not.
    1c Development activity & breakage risk       Both are maintained, with releases in 2026. -t & -i are decades old in both.
    1d What it needs to function                  Root, the mail system's queue & its configuration. HRProtect opens no connection: the mail system sends what
                                                  it sends, as its administrator set it to.
    1e Can it be sandboxed or isolated            No. PHP runs it as root, outside any sandbox, because a mail system queues what it is handed with privileges
                                                  of its own, which a sandbox would take away.
    1f Security options & hardened configuration  The Email Core's checks of the address, no control character in a header or a line, & -i, so a line of one
                                                  dot does not end the message early.
    1g Could another dependency do this better    For a log forwarder, the forward file, events.jsonl, which nothing mails.
    1h Origin & supply chain risk                 Postfix's & Exim's own projects, from each distribution's signed archive.
    1i Dependency traps for existing installs     None. HRProtect installs no mail system, & where there is none the Digest part says that it is unable, &
                                                  nothing is mailed.
    2a System package versus a source build       The system's: Postfix 3.8.6-1ubuntu0.1 or Exim 4.97-4ubuntu4.10 on Ubuntu 24.04, & Postfix 3.7.11-0+deb12u1
                                                  or Exim 4.96-15+deb12u12 on Debian 12.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       None is asked, because no two mail systems print a version alike. The approval is for the package the
                                                  distribution keeps current.
    2d Licensing implications of the build        Postfix is under the IBM Public License 1.0 or the Eclipse Public License 2.0, & Exim under
                                                  GPL-2.0-or-later. Each is run as a program & never linked.
    3a Distribution method                        The distribution's package, which an administrator installs.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      Nothing of HRProtect's installs it.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/25/2026 | 01/01/2028 | `0e942d7c755d8d50` | CURRENT |
