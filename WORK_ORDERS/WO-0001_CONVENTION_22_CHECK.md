# WO-0001 A check for convention 22

**ID:** WO-0001
**Status:** DONE
**For:** Canon (the HRProprietary chat)
**Size:** Medium. One new check in each checker, its negative tests, & one pass over the call sites it reports.
**Answers:** AUD-0003, ASP-0008
**Opened:** 2026-12-08
**Measured against:** HRProprietary `main` at `0885033`

## Why

Convention 22 guards the security boundary: no dependency command runs unsandboxed. It is the only boundary rule with no check. AUD-0003 found it held by hand at 129 call sites. Eight pipeline sites were traced by hand & all comply, but nothing fails when the next one does not.

## What to build

A new check, `sandbox`, in `hrconvert2-check.py`, & a coarser version in `hrconvert2-check.sh` if Bash can do it honestly. If it cannot, mark it PYTHON ONLY, as `locals` is.

### Calls it reads

`exec`, `shell_exec`, `system`, `passthru`, `proc_open`, `popen`, `pcntl_exec`, & the backtick operator, which is `shell_exec` by another name. Calls inside a string literal are not calls: setupCore.php writes `exit(1)` into a generated file, & depends.php holds `exit(...)` in a version command.

### Files it reads

The entry point, everything under `Resources/`, & `Example/`. Not `Documentation/Build`, & not `Resources/Pipelines/ScanCore/ScanCore`, which is a program of its own with its own checker.

### A call passes when any one of these is true

1. **Its command comes from a sandbox.** The command argument is a variable that the same function assigns from `sandboxCommand()`, directly or through the second element of the pair it returns, or from `runPipelineCommand()`, or from `limitCommand()` applied to a variable that itself passes.
2. **It is inside a trusted runner.** The function exists to run a command its caller already wrapped: `runPipelineCommand()`, `runAsAccount()`. List them by name in the check, each with a one-line reason, as `exit` lists its three exempt functions. A runner joins the list only by a change to the checker, which makes the decision visible in review.
3. **It carries a written exception.** A comment within the eight lines above the call, or in the function's preface, contains the phrase **`does not use sandboxCommand()`**, followed by a reason. That is the wording the OpenSCAD pipeline already uses: *"This does not use sandboxCommand(), because includes need a whole directory visible."* A fixed phrase makes the check reliable. A free-form comment cannot be told from an unrelated one.

### A call fails otherwise

The message must tell a less capable model what to do, without knowing why:

```
SANDBOX  Resources/Engine/engine.php:4029  exec() runs a command that does not come from sandboxCommand().
         Wrap it with sandboxCommand(), or, if it cannot be sandboxed, write
         // / This does not use sandboxCommand(), because <reason>.
         in the lines above it.
```

## What it will find

Measured at `0885033`, with a rough script that approximates rules 1 & 3:

| | Calls |
| :--- | ---: |
| Command visibly from `sandboxCommand()`, `runPipelineCommand()` or `limitCommand()` | 34 |
| A nearby comment mentions a sandbox | 22 |
| Neither | 73 |

Most of the 73 are not dependencies parsing a stranger's file. They are process & system management: `kill`, `ps`, `pgrep`, `systemctl`, `uname`, `apt-get`, `chattr`, `command -v`, & version probes. Convention 22 already allows these: *"a package manager installs to the machine… a probe that asks a tool for its version has to reach that tool where it actually lives."* What it requires is the written reason, & most of them do not carry it in a form a check can read.

**Expect one pass of about 70 one-line comments**, plus a handful of sites to look at properly. The ones worth a real look first:

- `Resources/Pipelines/Model/pipeline.php:91` & `:112`: PyMeshLab probes, run unsandboxed on a host where hostile models are parsed. Is anything but a fixed import or version string passed?
- `Resources/Pipelines/Identify/pipeline.php:65`, `Data/pipeline.php:84`, `Shared/archiveExtraction.php:175` & `:226`, `Shared/workFolder.php:83`: `proc_open` on a `$commandToRun` built elsewhere. Confirm each is sandboxed upstream, then either pass it through rule 1 or name its builder a trusted runner.
- `Resources/Engine/Cores/pipelineCore.php:1098`: inside `runPipelineCommand()` itself, so this is rule 2's first entry.

The rough script will have misjudged some sites in both directions. The check, once written, is the authority, & its first run is the real list.

## Negative tests, before the check is trusted

Plant each in a test copy & see the check fail:

1. An `exec($command)` in a pipeline, where `$command` is a plain string.
2. A `shell_exec` in backticks.
3. A `proc_open` whose command variable comes from `sandboxCommand()` in a *different* function.
4. An exception comment that says *"is not sandboxed"* instead of the fixed phrase.
5. An exception comment eleven lines above the call.

& see it pass:

6. The OpenSCAD pipeline as it stands.
7. A call inside a string literal, as in setupCore.php.

## Done means

- Both checkers agree, or the Bash one is marked PYTHON ONLY.
- Every negative test fails as planted & passes when removed.
- The gate is clean on canon: every reported site is wrapped, annotated, or a named trusted runner.
- ABOUT_QUALITY_CONTROL.txt lists `sandbox` with what it cannot see, in the house style: it cannot follow a command across functions, & it trusts the phrase, not the reason after it.
- CODING_CONVENTIONS.txt convention 22 names the fixed phrase.
- ENGINE_CHANGELOG.txt has its line.

## Afterwards

The applications take the check at their next canon sync. Purple Team then marks convention 22 **E** in AUD-0003's successor & closes ASP-0008's first item.

2026-12-23, recorded by the Quality Manager. **Done.** HRProprietary v5.1.7 is public with it, #27. Both checkers hold it, `ABOUT_QUALITY_CONTROL.txt` lists it with what it cannot see, & convention 22 names the phrase. The products take it at their next sync.
