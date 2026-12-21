# WO-0015 When one pipeline fails, the next gets a fair try

**ID:** WO-0015
**Status:** READY
**For:** HRConvert2
**Size:** Medium to Large: the Pipeline Core, two pipelines' declarations, a suite, & the end to end test
**Waits for:** nothing to start, & the dependency approval chat's answer on Blender to finish. It is built beside [WO-0012](WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md).
**Answers:** the Owner's decision of 2026-12-21, [MN-0009](../MEETINGS/MN-0009.md), & [NCR-0033](../RECORDS/NCR/NCR-0033.md), correction 3
**Opened:** 2026-12-21
**Measured against:** HRConvert2 v4.4.8, `12e6fa1`, whose Pipeline Core is canon's v5.1.0, byte for byte

## Why

Where two pipelines convert the same pair of formats, the Pipeline Core tries the next one when the first fails. Today that almost never happens:

- **Only the Model family has two pipelines, & they share 4 of the 140 pairs they convert between them:** fbx to gltf & glb, & back.
- **Blender could stand behind up to 38 more, & does not.** A pipeline has one priority for every pair it declares. Blender's puts it first, so it had to give up each pair Assimp & trimesh should do first. Where they fail on one of those, the user gets an error, even with Blender installed & able to do it.
- **A fallback is told to the log & to nobody else.** On the 4 shared pairs Blender goes first because it keeps a model's animation. Where it fails & the Model pipeline answers, the animation may be gone, & the user is not told.
- **Each command has a time limit, & the conversion has none,** as `config.php` says of `--Maximum Per Conversion Runtime--`. So each fallback adds the next pipeline's whole limit to the wait.

HRConvert2 builds this & canon takes it, in the order [SOP-004](../SOP/SOP-004_ORCHESTRATION.md) gives. It is the only product with two pipelines for one conversion, & its tests run real converters, so it is the one place a fallback can be seen to work.

## What must hold, whatever the design

The design is in the notes HRConvert2's chat wrote with the Owner, in Town_Archive. Where they & this order differ, say so & ask him.

1. **Nothing gets round a gate.** Each pipeline's own gate program judges the file before that pipeline reads it, & a refusal ends the conversion, as today. Anyone can choose the second reader by making the first one fail, so the second is gated & sandboxed as though it were the first.
2. **Blender is judged as a second reader before it is one.** Today it reads a file because a user asked for a blend, a dxf or a preview. As a second reader it is handed whatever the first one could not read, & whoever made the file decides that. So the dependency approval chat judges each of the six inputs first, by a pull request here. The Quality Manager recommends stl, fbx, gltf & glb, 24 of the 38, which Blender reads with Python add-ons. obj & ply, the other 14, it reads with its own C++ readers, so they stay with the Model pipeline alone unless that chat finds otherwise.
3. **The first choice for every pair stays what it is.**
4. **The wait has an end.** All the attempts at one conversion share a limit, & `config.php` says what it is.
5. **Nothing a failed attempt wrote is left,** a gltf's buffer as well as the gltf, or is ever taken for a result.
6. **The user is told** when a second choice answered, & what the file may lack.
7. **The six values a pipeline returns stay six.** So canon takes the Pipeline Core & two declarations, & no other pipeline is rewritten.
8. **A server with one pipeline for a conversion behaves as it does today.**

## What to build

1. **A pair may have a place of its own in the order,** in a pipeline's declaration, beside the one priority it has for the rest. ModelBlender then declares each of the 38 that item 2 above lets it, & goes second on them.
2. **The rest of the notes' design,** within what must hold.
3. **A suite in `Documentation/Build/Tests`,** which hands the dispatcher stand-in pipelines that fail in each way below. It names no application, so canon takes it with the code.
4. **The end to end test** makes the first pipeline fail on a real file, & sees the second convert it.
5. **The reconciliation record** says what changed, why & how to take it.
6. **This version's CHANGELOG says plainly what v4.4.8's "Harden handling of OBJ files." fixed.** NCR-0033 is published, & asks for it.

## Tests, including the ones that must fail

- **Each way of failing.** The first pipeline exits & leaves nothing, leaves an empty file, crashes partway, runs out of time, is stopped by the memory ceiling, has no tool installed, or has a lapsed approval where the administrator requires current ones. Each time the second converts the file, whole, with nothing of the first beside it.
- **The gate refuses.** No other pipeline opens the file. With that rule taken out, the suite fails.
- **A pair Blender had given up,** such as stl to glb. The Model pipeline is made to fail, & Blender converts it. With the pair's own place taken out of the declaration, it fails.
- **Two converters that each hang.** The conversion ends within the shared limit. With the limit taken out, it does not.
- **The first choice for all 140 pairs,** printed before & after, is the same list.
- **The page** says so when a second choice answered, & says nothing when the first did.

## Done means

An HRConvert2 release carries it, & its inspection under WI-003 saw the tests pass & fail as above. Canon then takes it, in [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md).
