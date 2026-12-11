# Release Records

One record per inspected release, written by the Inspector under [WI-003](../../WI/WI-003_RELEASE_INSPECTION.md). Named `REL-<product>-<version>.md`. A record is never edited after its decision, except to append a dated note.

## Re-inspection

A re-inspection that reaches a new decision appends a dated note to the same record. The note's first line after its heading is a `**Result:**` field, such as `**Result:** PASS, on re-inspection of delivery 3`. The header's decision stays as it was. A record's decision is its **last** `**Result:**` field, & that is what [`release_gate.py`](../../TOOLS/release_gate.py) reads.
