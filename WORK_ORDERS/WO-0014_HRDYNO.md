# WO-0014 HRDyno, an application that runs the whole Engine

**ID:** WO-0014
**Status:** IN PROGRESS
**For:** HRDyno's own chat, which hands each part to Canon
**Size:** Large, in four parts. Each part can ship by itself, & is worth having if the next one never comes.
**Waits for:** [WO-0012](WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md), which settles what it starts from
**Answers:** [ASP-0013](../ASPIRATIONS/ASP-0013_QC_APPLICATION.md), [NCR-0016](../RECORDS/NCR/NCR-0016.md) item 7, & the cause of [NCR-0036](../RECORDS/NCR/NCR-0036.md)
**Opened:** 2026-12-21
**Measured against:** HRProprietary `main` at `fc58f42`, v5.1.6

## Why

**Canon is accepted without being tried.** [SOP-005](../SOP/SOP-005_RELEASE.md) has the Owner test each release by hand, & canon gives him nothing to open. He wrote on v5.1.6's release, HRProprietary #26: *"Cannot test engine fully without first pushing back to a capable product."* At v5.1.6:

- **No suite converts a file.** The 21 suites hold the Engine's rules, most of them a function at a time, & none runs a converter.
- **Three of the Engine's twelve cores run in no application here:** the Page, Storage & Encryption Cores. The kit's README says so. Nothing here asks for pages, libraries or a scheduled command either, which HRCloud3 & HRProtect live on, & the kit holds no interface for either example, so neither can draw a page.
- **The worked example is a copy that fell behind.** `Example/HRConvert2` is how canon came to ship 16 approvals that are not true of it, NCR-0036.
- **Nothing takes its updates from canon.** So each Inspector tests the upgrade with a stand-in of his own, & it counts as a reading, NCR-0016 item 7.

HRDyno is canon's own application. A dyno is the stand where an engine is bolted down & run flat out with no car around it. HRDyno accepts everything the library holds, so a canon release is tried on what it ships: by the suites, by an Inspector & by the Owner.

## Who builds it

**A chat of its own builds HRDyno, & canon's repository holds it.** The Owner asked which it should be on 2026-12-21, & this is the Quality Manager's answer ([MN-0009](../MEETINGS/MN-0009.md)).

- **A chat of its own,** because the chat that builds the Engine should not also build the stand that passes it. It would carry the same assumptions into both. A chat that has never seen the Engine has to work from the kit's README, which is a real test of that README. It also leaves the canon chat free for [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md).
- **Canon's repository,** because a pipeline added to canon needs its line in HRDyno's contract in the same commit. A product of its own would need a release & an inspection for every canon release, for an application no user installs.
- **So it works as a product's kit does.** It builds on canon's newest tag, & delivers under `hrdyno/` in Town_Archive. Canon takes each part into its next version, & that version's inspection covers both. From then on the canon chat keeps the contract's lists & the manifest up to date, as it does the Example's today. Part 4 is canon's own.

## What must hold, in every part

1. **It answers this machine alone, & only while root runs it.**
   - Its pages do nothing until root starts the bench in a terminal, & nothing again once that command ends, however it ends. So a page asks a running process, by a socket that process holds for example, & never a file a killed command would leave behind.
   - A request from another address, through a proxy or for another host name is refused.
   - Each press carries a key that command printed, so a website open in the same browser can press nothing.
2. **A page sends a name, & nothing else.** Root's command holds a fixed list of runs & starts only what that list names. No command, path, option or file name is ever taken from a page.
3. **A run is a registered tool,** under [SOP-007](../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md), & the same tool whether a suite, an Inspector or a button starts it.
4. **It is thin.** It supplies what the kit's README says an application must, & no more. Six functions the library's pipelines call are in no part of the Engine, only in `Example/HRConvert2`: `verifyFile()`, `findFreeOutputName()`, `placeSessionFile()`, `getFiles()`, `coverResolvedImageMagickPolicy()` & `metadataOperationFormats()`. An application that takes those pipelines has to copy them, as HRDyno will & HRCloud3 would. Say in the status notes which belong in the Engine. HRConvert2 defines each one too, so moving one touches it, & the Owner decides that.
5. **It leaves the machine as it found it.** It has a folder & a data location of its own. It changes no other application's files or settings, & no run installs or removes a package. The Engine has no command that takes an application away, so HRDyno's document lists what installing it writes outside those two folders, & how to take each away.
6. **Products still build first.** Nothing is developed in HRDyno. It shows that what canon took from the products works beside everything else canon holds, & it replaces no product's own tests.
7. **It lives in `Example/HRDyno`, & goes into no product.** An Engine upgrade is a folder copy, & a contract that accepts everything must never sit where someone copies from.

## What to build

### Part 1. The application

1. `Example/HRDyno`, begun from `Example/Starter`, with the entry point `dynoCore.php`. `assemble-example.sh` takes it as a third name.
2. Its contract accepts every pipeline, shared module & gate program in the library. It pins every core but the Page Core, which comes with part 3.
3. Its manifest names every dependency the library runs, with the sandbox profiles & build scripts WO-0012 settles. `--setup --output-supply-chain` from it is canon's supply chain report.
4. A suite that fails, by name, where the library or the Engine holds something HRDyno does not accept. So nothing is added to canon & left untried.

### Part 2. The bench, in a terminal

1. One command lists the runs. Another starts one of them, or all. Each run says what it covers & which registered tool it is.
2. **Conversions.** Every route each pipeline offers, through the real converter in its real sandbox, judged by what is in the output & not by its being there. HRConvert2's `Documentation/Build/hrconvert2-test-e2e.py` is the model. Each run makes its own samples, so none is another person's work.
3. **The rest of what the Engine does:** archive, extract, OCR, identify, strip metadata, merge & split; scan, quarantine & restore; sign in, libraries & their encryption; a workflow, a scheduled command & the listener. The Engine's own suites are runs as well.
4. **The report,** short enough to paste into an acceptance: the version, the machine, each run's count, & in plain words what was skipped & why. A skipped run never counts as passed.
5. **The upgrade, as a registered tool.** Handed two canon trees, it assembles HRDyno from each, packs the second as GitHub packs a tag, & has the first update itself to it inside `contained-install.sh`. A real `-u` from HRProprietary's tags cannot work: the updater looks for the application at the top of the package, & the kit is not an application. HRProtect's `hrprotect-upgrade.sh` is the model.

### Part 3. The buttons

1. Pages drawn by the Page Core, with a button for each run. HRDyno is the first application in canon to use it.
2. Served by Apache with mod_php, as every product is, so what the Owner sees is what a product's user gets.
3. A press shows the same result in the page & in root's terminal.

### Part 4. The old example goes

Once one canon release has passed with both, & HRDyno's runs cover every check the Example's assembly gives, `Example/HRConvert2` is taken out. The Starter stays as the copy to begin from. A reader who wants to see a whole application is sent to HRConvert2's own repository. The checkers & suites that run from the Example's assembly run from HRDyno's, & each is calibrated again.

## Tests, including the ones that must fail

Each fault is planted in a scratch copy.

- **Part 1.** Take out one accepted pipeline, one gate program, one core's pin & one manifest entry, & add an empty pipeline folder to the library. The suite fails on each, by name.
- **Part 2.** Break one pipeline's command: its route fails, by name. Take one converter away: its routes are skipped, the report says why, & no count rises. Break the updater's merge of settings: the upgrade tool fails.
- **Part 3.** With the bench not started, stopped by hand & killed outright, every page refuses & nothing runs. With it started, each of these is refused & nothing runs: a request from another address, one carrying a proxy's header, one for another host name, one without the key, a name not on the list, & a listed name with anything added to it.
- **Every part.** Installed & run in full beside an installation of HRConvert2, it leaves every file of that installation & its data as it was. `approval_check.py` on the tree gives 0 `OUTSIDE` & 0 `FAIL`. Each new tool says what it needs of its host, & stops with a reason where that is missing, as [NCR-0034](../RECORDS/NCR/NCR-0034.md) asks.

## Advice on order

The Owner may set any of these aside.

- **After WO-0012, & beside WO-0016.** HRDyno starts from the library, profiles & approvals WO-0012 settles, & WO-0016 changes other files.
- **Parts 1 & 2 early.** Until part 2 ships, each canon release is accepted untried.
- **Part 1 before November 2027,** when the audit season opens & the report is wanted.

## The Quality Manager's part

- **When part 1 ships:** `approval_check.py` reads HRDyno, & a weekly check names any dependency a product declares & HRDyno does not. Products build first, so one may hold what canon has not taken yet: HRConvert2 has eight today, Blender among them. The report is then never taken for whole when it is not.
- **When part 2 ships:** SOP-005's hand test of a canon release, & WI-003's step 8, are done with HRDyno.

## Done means

The Owner opens HRDyno on his own machine before a canon release, runs what he wants to see, & writes his acceptance from it. An Inspector's upgrade test of canon is evidence, & NCR-0016 item 7 is closed. `Example/HRConvert2` is gone, & canon holds no copy of a product.

2026-12-23, recorded by the Quality Manager. **Part 1 is built, & waits for the Owner's freeze.** HRDyno's chat began it at 12:59 AM EST, from canon v5.1.7. It has more than part 1 asked for, at the Owner's word: one command that starts it in memory, a page that shows what `-v` prints, & buttons that run the kit's own suites. [WO-0021](WO-0021_CANON_NEXT.md) says how it comes into canon.

**What v5.1.7 changed since this order was measured:** the Engine has thirteen cores, the App Core among them, which comes with part 3; the library calls seven functions that only the Example defines, `previewOperationFormats()` being the new one; & there are 30 suites.

2026-12-23, recorded by the Quality Manager. **The Owner froze part 1 at 4:40 AM EST,** candidate 5, `9c92015`. Its chat stamped it v5.1.8, ran its own two suites & its planted faults, & marked `hrdyno/part1-final`, `dd9ddc0`, at 4:56. It merges into canon's master without a conflict. Canon's chat has it from there, by [WO-0021](WO-0021_CANON_NEXT.md).
