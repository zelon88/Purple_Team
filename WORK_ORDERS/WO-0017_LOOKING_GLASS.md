# WO-0017 The looking glass, a live view of a running Engine

**ID:** WO-0017
**Status:** READY
**For:** Canon. HRProtect adds its own rows, item 4, in a release of its own.
**Size:** Medium to Large, in five items. Each can ship by itself, in any version, & the first is worth having alone.
**Waits for:** nothing
**Answers:** the Owner's request of 2026-12-21, & [NCR-0037](../RECORDS/NCR/NCR-0037.md)
**Opened:** 2026-12-21
**Measured against:** HRProprietary `main` at `fc58f42`, v5.1.6, with its worked example installed & its listener running

## Why

The Owner, 2026-12-21: *"I want to make a real time TUI for HRProprietary that shows nothing sensitive or personal, but just a looking glass into the engine to see what's going on inside a running instance."*

`--status` is one look. It counts the jobs & says nothing else of them, & it prints the folders data is kept in. The listener already holds most of what a live view needs: the budget, when each job began & how long it may run, the disks, & when the listener itself started. It also measures load & memory every ten seconds, & says so only in the log.

**Canon builds it.** The Owner first raised it with HRProtect's chat, on 2026-12-18. HRProtect runs no listener, so there is little there for it to watch.

## What it looks like

The sample the Owner saw & said yes to, corrected: a job may run for the Engine's own two minutes, `Load` is what the listener measures, & two totals are new. Its numbers are invented, & its layout is canon's to settle.

```
HRConvert2, Engine v5.1.6           19:24:07
Up 3d 04:12:55                     view only

ENGINE
Budget    [############-------]   63% used
Load      [#######------------]   37%
Memory    [############-------]   61%

JOBS NOW  4
Video     [#####----------]  0:42 of 2:00
Model     [#--------------]  0:08 of 2:00
Document  [---------------]  0:03 of 2:00
Image     [---------------]  0:01 of 2:00

SINCE 12/18 15:11
Done         1,284   Failed            11
Fell back        6   Gate refused       9
Deferred        17   Ended by force     0

MANAGERS
Core ok  Resource ok  Worker ok  Request ok

DISKS
Disk 1    412 GB free of 931 GB   ok
```

## What must hold

1. **Anyone may be shown it.** A picture of it could be posted in public.
   - It prints numbers, times, versions & fixed words from the code. It never prints a file's name or format, a folder, an account, an address, a session, a workflow's name, a process number, the machine's name or a line of the log. Of a job it prints the pipeline alone, `Video`, by the Owner's choice of 2026-12-21.
   - The application's name is the code's own, from `defaultApplicationName()`. `$ApplicationName` is a setting, so it holds whatever an administrator wrote there.
   - **The side that draws checks what it is handed.** A value is a number within its bounds, or a word on a list in the code. Anything else is drawn as a dash. So a field added later shows nothing until somebody lists it, & nobody else's text reaches a terminal root may be sitting at.
2. **It only looks.** It asks the listener a question that changes nothing. It opens no port, writes no file, & has no key that stops or changes anything but itself.
3. **The instance does not feel it.**
   - Each look is one short question, & the next waits for its answer. No connection is held open. The managers take one message at a time, & a connection that says nothing holds the Core Manager for six seconds. A job that asked meanwhile was refused, [NCR-0037](../RECORDS/NCR/NCR-0037.md).
   - A look writes nothing to the log. With `--Verbose--` on, as the worked example & HRConvert2 ship it, one question to the listener writes six lines. At one a second that is 21,600 an hour.
   - No job waits for it, or fails because of it. With any manager frozen, a job takes no longer than it does today.
4. **Root's terminal stays root's.** Root hands `--status` to the web server's account with `runAsAccount()`, which takes the terminal away from it on purpose. A process of that account holding root's terminal can read what root types, & on many kernels can type for root. So where root runs the looking glass, root's own process draws. The account's process asks the questions & hands back answers, which root checks as rule 1 says.
5. **It says what it does not know.** A figure nobody measured is a dash, & never a zero, which is the mistake ABOUT_MANAGERS.txt names behind two faults. A late answer is shown with its age. With no listener, or one still running an earlier release, it says which. The totals say since when they count, because a manager that is restarted begins again from nothing.
6. **The terminal is left as it was found,** however it ends, & nothing typed meanwhile reaches the shell.

## What to build

1. **The screen.** One command that draws, about once a second, what the listener holds today: the budget, load & memory, each job with how long it has run & how long it may, the managers, each disk by number, & how long the listener has been up. Where its output is not a terminal it prints one plain frame, with no control characters, & ends. That frame is also what a suite reads.
2. **What each job is.** A job takes its budget before its pipeline is chosen, & may run several, so it says which as each begins. `runConversion()` & `runOperationPipeline()` are the two places that know. The listener keeps the name only if the contract accepts it. A job that has named none is drawn by one fixed word.
3. **The totals.**
   - Done, failed, fell back & refused by the gate: each job counts its own, as the Pipeline Core judges them, & hands the counts back with its budget. A job that dies in PHP hands its budget back too.
   - Deferred & ended by force: the Resource Manager already decides both, & counts them.
4. **Rows an application adds.** A fixed label, a kind of value & a function that gives it. The kinds are a count, a share, a time, a length of time & a word from a list. The Engine checks & formats the value, so an application cannot show a name by mistake. This is how HRProtect is seen, with no listener: the scan in progress & its tally, when each timer last ran & next will, & the state of its scanners. Its `scan.state` also holds the path being scanned, which is what the rule is for.
5. **NCR-0037.** A manager that gets no answer says so, & the job's own rule decides. The record has a fix of one line in each of two files, already tried.

Its line in `-h`, its place in ABOUT_COMMAND_LINE_ARGUMENTS.txt, & a section of ABOUT_MANAGERS.txt that gives the six rules go with item 1.

## Tests, including the ones that must fail

No suite in canon starts a listener today, & HRConvert2's drop-in test only restarts one that is already running. The worked example, installed inside `contained-install.sh`, runs a real one, & every figure here was measured there. Each fault is planted in a scratch copy.

- **Rule 1.** Give a marked name to everything a person or an administrator can name: a file, an account, a session, a workflow, a data folder, the application & the machine. Run jobs on them, keep every byte the looking glass writes, & find no mark. Then plant a marked word in the listener's answer, in a pipeline's name & in a count, & an escape sequence where a number belongs. Each is drawn as a dash.
- **Rule 3.** With `--Verbose--` on, a hundred looks add no line to the log. With each manager frozen in turn, a job takes no longer with the looking glass open than without it.
- **Rule 4.** While root runs it, no process of the web server's account holds the terminal. Hand it one, & the suite fails.
- **Rule 5.** Stop the listener, freeze the Resource Manager, & ask a listener of v5.1.6. Each time the screen says so, with dashes & no zeros. Kill the Resource Manager, & once it is back the totals say they began again.
- **Rule 6.** The terminal is put back after Ctrl-C, after a stop signal & after an error.
- **Left open,** ten thousand looks leave its memory, & the listener's, where a hundred did.
- **NCR-0037.** Its table, every row, with `--Require Resource Awareness--` off & on. With v5.1.6's two files put back, three rows fail.

## Advice

The Owner may set any of it aside, & canon may find better.

- **An option of `--status`, such as `--status --watch`.** The kernel gives the listener's key to a fixed list of commands, & `--status` is on it. A new command would have to join that list, which moves the kernel's version & every application's pin of it.
- **An answer of its own from the listener.** The answer to `status` holds the data folders, & works out limits that can write a warning each time. An answer that never holds a folder cannot leak one.
- **One process that stays, where root runs it,** started as `runAsAccount()` starts one, & writing its answers down a pipe. Starting `--status` afresh for each look is two starts of PHP for root: 0.13 seconds of processor here, & more on a Raspberry Pi. A question to a listener takes half a millisecond.
- **Nothing new to install or approve.** PHP & its Pcntl extension were tried on 2026-12-21, & are enough to draw, to end on Ctrl-C or on `q` & Enter, to put the terminal back, & to keep what is typed from the shell. No manifest names `stty`, `tput` or PHP's Readline extension, so a key that acts the moment it is pressed would need an approval first.
- **Narrow, & in words.** The sample is 44 columns wide, so it can be read on a phone over SSH. Words carry the meaning, & color only helps.
- **Load can pass 100%.** It is the one minute load average over the number of processors.
- **If it is taken in bites,** items 1 & 5 first, then 2 & 3, then 4.

## Done means

The Owner leaves it open in a terminal while an instance works, sees what the Engine is doing as it does it, & could post a picture of it. An Inspector saw the tests above.
