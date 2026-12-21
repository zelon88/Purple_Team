# WO-0010 The pipeline library's Model pipeline asks the gate

**ID:** WO-0010
**Status:** DONE
**For:** Canon
**Size:** Medium: seven programs taken from HRConvert2, one pipeline & one example changed, one Engine document, & a suite of canon's own
**Answers:** NCR-0033
**Opened:** 2026-12-21

## Why

Canon's pipeline library carries the Gate Core, but no gate program, & its Model pipeline, v4.3.4, names none. Canon's own `Documentation/ABOUT_THE_GATE.txt` says so. So every `mtllib` line in a visitor's OBJ reaches Assimp's material library parser, inside the sandbox, in any application that accepts the library's Model pipeline, as canon's `Example/HRConvert2` contract does.

NCR-0033 found HRConvert2's own gate passed one such line, an OBJ that names itself as its material library, & HRConvert2 v4.4.8 fixed it. HRCloud3 accepts no pipeline, so it is not exposed, & takes this from canon. Canon is the last product the record holds open.

## What to build

1. **The gate programs, into the library.** HRConvert2's `Resources/Pipelines/Gates/` as its `master` holds it at `12e6fa1`: `obj.php` & `gltf.php` at v4.4.8, `stl.php`, `ply.php`, `off.php`, `3ds.php` & `dae.php` at v4.3.9, & `index.html`. Canon's `ABOUT_THE_GATE.txt` already describes them as the example to write a program from. Each is taken as canon takes any file from a product, app-agnostic, with the version SOP-005 gives it in canon.
2. **The Model pipeline names them,** in `$PipelineGates`, a program for each input extension one judges, as HRConvert2's Model pipeline did until its v4.4.6. The programs were written for the readers that pipeline ran then, which are the readers canon's still runs.
3. **`Example/HRConvert2` takes the gate.** Its contract accepts the programs in `$EngineAcceptedGates`, & its `convertCore.php` pins the Gate Core with `$RequiredGateCoreVersion`, so the example an application is built from has the gate. Neither does today. Any other example that accepts the Model pipeline does the same.
4. **`ABOUT_THE_GATE.txt`** says the library carries the programs & which pipeline names them, in place of the paragraph that says it names none.
5. **The reconciliation record** says what was taken, from where & at what version.

If [WO-0007](WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md)'s Model pipeline comes to canon in the same release, it is HRConvert2's v4.4.6 & names its own five programs, & that meets item 2. Either way the programs in item 1 come first.

## Tests, including the ones that must fail

- A suite of canon's own hands `obj.php` OBJ files as the Gate Core does, & sees what the program does with each `mtllib` line:
  - A library named as the OBJ itself is left out of the copy the pipeline reads.
  - A line with a vertical tab before `mtllib` & for the space after it is read as a `mtllib` line, & left out where its library is the OBJ itself.
  - A plain library name that is not the OBJ's own is kept, & one named by a path, a drive, a scheme or the folder above is left out, as before.
- The suite fails, with a count, for each of the two faults HRConvert2 plants for this in `Documentation/Build/hrconvert2-faults.txt`: F34, which keeps a library named as the OBJ itself, & F35, which takes only a space or a tab after `mtllib`. HRConvert2's `Documentation/Build/hrconvert2-test-e2e.py`, parts 3.20 & 3.21, is the model, through a whole conversion.
- The Engine's suites pass from canon's root as before, `test_gate-cli.php` among them, & `--build --pins` checks the new pins.

## Done means

A canon release carries items 1 to 5, & its inspection under WI-003 saw the suite pass & fail as above. NCR-0033 then closes.

2026-12-21, recorded by the Quality Manager. **Done in HRProprietary v5.1.6,** release pull request #26, inspected in [REL-HRProprietary-v5.1.6](../RECORDS/RELEASES/REL-HRProprietary-v5.1.6.md). The suite is `test_gate_programs-cli.php`, T-HRPROPRIETARY-030, which failed on F34 & F35 as asked. What changed from the order:
- All seven programs take v5.1.6, canon's number, whatever each was stamped in HRConvert2.
- [WO-0007](WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md)'s Model pipeline did not come with it, so item 2 was met as written.
- Item 4's document says more of canon's Model pipeline than its code does, finding 2. WO-0012 item 7 has it.
