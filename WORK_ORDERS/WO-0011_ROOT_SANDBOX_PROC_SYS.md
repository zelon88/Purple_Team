# WO-0011 A sandbox root builds shows its tool /proc/sys read only

**ID:** WO-0011
**Status:** DONE
**For:** Canon
**Size:** Small: seven lines of one function, a changelog line & a test
**Answers:** NCR-0035
**Opened:** 2026-12-21

## Why

Where root builds a sandbox, the Engine's `sandboxCommand()` leaves the host's kernel settings beneath `/proc/sys` open to the tool inside, because the user namespace maps that tool to root & bubblewrap's own read only cover of `/proc/sys` never takes for root. NCR-0035 says how it was found & whom it reached. HRProtect v1.0.0 mends it in its copy of the Engine. Canon's Engine does not, so an application on it that runs a scanner as root, which canon's scanner pipelines allow by their command line usage, is exposed.

## What to build

1. **Take Change 16** from HRProtect v1.0.0's `Documentation/ENGINE_RECONCILIATION_HRPROTECT.txt`, at HRProtect's `main`: where `$RunningAsRoot` is TRUE, `sandboxCommand()` adds `--ro-bind /proc/sys /proc/sys` straight after `--proc /proc`. A sandbox any other account builds is built as before.
2. **`ENGINE_CHANGELOG.txt`** has its line, & the reconciliation record says Change 16 is taken.

## Tests, including the ones that must fail

- A suite of canon's builds a sandbox as root through `sandboxCommand()`, & runs in it a tool that opens one kernel setting beneath `/proc/sys` for writing & never writes. The open is refused, `Read-only file system`. Built by another account, the same open is refused as before, & the flag causes it no error.
- The suite fails with the flag taken out. HRProtect's part 25 of `hrprotect-e2e.sh` & its fault F100-17 are the model.
- Every suite canon runs passes as before.

## Done means

A canon release carries it, & its inspection under WI-003 saw the suite pass & fail as above. NCR-0035 then closes. It can ship in the same release as [WO-0010](WO-0010_MODEL_PIPELINE_GATE.md).

2026-12-21, recorded by the Quality Manager. **Done in HRProprietary v5.1.6,** release pull request #26, inspected in [REL-HRProprietary-v5.1.6](../RECORDS/RELEASES/REL-HRProprietary-v5.1.6.md). Change 16 is taken byte for byte. The suite is `test_sandbox_root-cli.php`, T-HRPROPRIETARY-031, which failed with the flag taken out as asked. Nothing changed from the order.
