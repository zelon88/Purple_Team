# ASP-0013 A QC application that runs the whole Engine

**ID:** ASP-0013
**Status:** READY
**Product:** HRProprietary
**Answers:** NCR-0036, NCR-0016 item 7
**Discussion:** MN-0008
**Work order:** [WO-0014](../WORK_ORDERS/WO-0014_HRDYNO.md)

## As conceived

The Owner, 2026-12-21: *"For 2027 we should probably have a process to build the engine itself, with a placeholder testing / QC app specifically for running tests and outputting this stuff. Basically a "Tester" app but with a cooler name. Maybe it could have buttons for triggering codepaths or features."*

By *this stuff* he means the supply chain report. HRConvert2 prints it today, because it carried every dependency before the other products began adding their own.

## Purple Team note

**It is worth more than the report.** Canon is tested on `Example/HRConvert2`, a copy of a product that has moved on. That is how canon came to ship 16 approvals that were true of HRConvert2 & not of canon ([NCR-0036](../RECORDS/NCR/NCR-0036.md)). An application of canon's own would:

- take the Example's place, so there is no copy to fall behind;
- accept every pipeline, gate program & core in the library, so a canon release is tested on what it ships;
- take its updates from HRProprietary's own tags, so a canon release has an upgrade to test ([NCR-0016](../RECORDS/NCR/NCR-0016.md) item 7);
- print one supply chain report for each reference platform, with every dependency in it.

**What must hold, or it does harm:**

1. **It can never be put on a live server.** A button that runs a code path is a remote control. It answers this machine alone, runs only inside canon's own test container, refuses anywhere else, & is in no product's release.
2. **It is thin.** A contract, a manifest, sandbox profiles & buttons. What a button runs is the Engine's own code. If a button needs code of its own, it is testing itself.
3. **A button runs a registered suite,** under [SOP-007](../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md). Otherwise what it shows is a rogue test's, & counts for nothing.
4. **It replaces no product's own tests.** An application that accepts everything proves the Engine. [NCR-0035](../RECORDS/NCR/NCR-0035.md) was true of HRProtect alone, because of the account it runs as.
5. **Its manifest names every dependency any product declares,** & a check says so when one is missing.

## Questions before it is SHAPED

- **The name.** The Quality Manager suggests **HRDyno**: a dyno is the stand where an engine is bolted down & run flat out with no car around it. The Owner names it.
- **What becomes of `Example/HRConvert2`,** which is also the worked example a new application is written from. `Example/Starter` may be enough.
- **Pages, or the command line first?** The suites need only the command line. Buttons can follow.
- **When.** Not before WO-0008 & WO-0012. HRConvert2's manifest names all 28 dependencies HRProtect declares & all 25 of HRCloud3's, as of 2026-12-21, so its report is still whole & nothing waits on this. It is wanted before the audit season opens in November 2027.

## The work order, 2026-12-21

At 17:49 EST the Owner took the name **HRDyno** & asked for the order: [WO-0014](../WORK_ORDERS/WO-0014_HRDYNO.md). What changed from the note above:

- **Where it runs.** Rule 1 kept it inside canon's test container. The Owner has to try canon by hand on a machine of his own, as his acceptance of v5.1.6 says. So it may be installed, & its pages answer that machine alone, only while root runs the bench.
- **Updates.** It cannot take them from HRProprietary's tags. The updater looks for the application at the top of the package, & the kit is not one. A registered tool packs one & runs the upgrade.
- **The report.** Its manifest names what canon's library runs, & not what a product holds ahead of canon, so rule 5 becomes a check that names the difference.
- **The questions.** `Example/HRConvert2` goes, in the last part. The terminal comes first & the buttons after. It follows WO-0012, & a chat of its own builds it, in canon's repository.

2026-12-23, recorded by the Quality Manager. **Part 1 is built,** & waits for the Owner's freeze. [WO-0021](../WORK_ORDERS/WO-0021_CANON_NEXT.md) brings it into canon.

2026-12-30, recorded by the Quality Manager. **Part 1 shipped in canon v5.2.1,** which [REL-HRProprietary-v5.2.1](../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md) passed. Part 2, the bench in a terminal, is still [WO-0014](../WORK_ORDERS/WO-0014_HRDYNO.md)'s.
