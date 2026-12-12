# WO-0002 Bleeding Edge updates follow the default branch

**ID:** WO-0002
**Status:** DONE
**For:** Canon (the HRProprietary chat)
**Size:** Small. A low-quota job.
**Answers:** NCR-0004
**Opened:** 2026-12-08

## Why

The Engine fetches Bleeding Edge from `archive/refs/heads/master.tar.gz`. HRProprietary & HRProtect use `main`, so `-u=edge` cannot update an HRProtect installation. Bleeding Edge is a supported security channel.

## What to change

Recommended: fetch `https://github.com/<repo>/archive/HEAD.tar.gz`. GitHub serves the default branch there, whatever its name, so no setting is needed & a renamed branch never breaks an update again.

The alternative is an update branch in the application contract. It is more explicit, but it is one more value every application must get right, & the contract's strict mode would have to require it.

Either way:

- The help text, the config template's comment on `--Automatic Update Target Version--` & ABOUT_COMMAND_LINE_ARGUMENTS.txt stop saying "master" & say "the default branch".
- Check what the release fetch tool, `hrconvert2-release-fetch.sh`, assumes as well.

## Test

An edge update of a test installation pointed at HRProtect, which has no `master`, succeeds. One pointed at HRConvert2 still succeeds. Plant `master` back & the HRProtect case fails.

## Done means

The test above is in a suite, ENGINE_CHANGELOG.txt has its line, & NCR-0004 can close once HRProtect takes the canon sync.

2026-12-12, recorded by the Quality Manager. **DONE.** Canon v5.1.2 shipped it: `-u=edge` installs the default branch. REL-HRProprietary-v5.1.2 inspected it, & it held. The Owner's ruling, MN-0005.
