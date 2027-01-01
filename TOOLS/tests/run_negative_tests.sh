#!/usr/bin/env bash
# Negative tests for the Purple Team tools.
# Each case plants a known fault & expects the tool's documented exit code.
# Usage:  bash TOOLS/tests/run_negative_tests.sh
# Exit 0 when every case behaves as expected, 1 otherwise.

set -u
TOOLS="$(cd "$(dirname "$0")/.." && pwd)"
REPO="$(dirname "$TOOLS")"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
PASS=0
FAIL=0

# Run a command & compare its exit code with the expected one.
expect() {
  local want="$1" name="$2"; shift 2
  "$@" > "$WORK/out.txt" 2>&1
  local got=$?
  if [ "$got" = "$want" ]; then
    echo "PASS  $name (exit $got)"; PASS=$((PASS + 1))
  else
    echo "FAIL  $name (wanted $want, got $got)"; sed 's/^/      /' "$WORK/out.txt"; FAIL=$((FAIL + 1))
  fi
}

# Build a clean fixture of four repositories that share one tool & one security pointer.
makeClones() {
  rm -rf "$WORK/clones"
  for repo in Canon AppA AppB; do
    mkdir -p "$WORK/clones/$repo/Tools" "$WORK/clones/$repo/.github" "$WORK/clones/$repo/Documentation"
    printf 'shared tool v1.0.0\n' > "$WORK/clones/$repo/Tools/check.py"
    printf '# Policy\nSee [full](../Documentation/SECURITY.md).\n' > "$WORK/clones/$repo/Documentation/README.md"
    printf '# Pointer\nSee [full](https://github.com/zelon88/%s/blob/HEAD/Documentation/SECURITY.md).\n' "$repo" > "$WORK/clones/$repo/.github/SECURITY.md"
    printf '# Full policy\n' > "$WORK/clones/$repo/Documentation/SECURITY.md"
  done
  cat > "$WORK/manifest.txt" <<'EOF'
canon   Canon
repos   Canon AppA AppB
shared  Tools/check.py
links   Documentation/README.md
policy  .github/SECURITY.md
EOF
}

D="python3 $TOOLS/drift_check.py"

makeClones
expect 0 "drift: identical copies pass" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; printf 'local edit\n' >> "$WORK/clones/AppA/Tools/check.py"
expect 1 "drift: undeclared change fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; printf '# / v1.0.0ur.\nshared tool\n' > "$WORK/clones/AppA/Tools/check.py"
expect 0 "drift: change with ur stamp is declared" $D "$WORK/clones" "$WORK/manifest.txt"
grep -q '^UNRECON' "$WORK/out.txt" && { echo "PASS  drift: ur copy reported UNRECON"; PASS=$((PASS + 1)); } || { echo "FAIL  drift: ur copy not reported UNRECON"; FAIL=$((FAIL + 1)); }

makeClones; for r in Canon AppB; do printf '# / v1.0.0.\nThe ur mark is written as v4.3.1ur.\n' > "$WORK/clones/$r/Tools/check.py"; done; printf '# / v1.0.0.\nThe ur mark is written as v4.3.1ur.\nlocal edit\n' > "$WORK/clones/AppA/Tools/check.py"
expect 1 "drift: ur stamp in the text declares nothing" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; printf '<?php\n$ToolVersion = '"'"'v1.0.0ur'"'"';\n' > "$WORK/clones/AppA/Tools/check.py"
expect 0 "drift: ur version variable is declared" $D "$WORK/clones" "$WORK/manifest.txt"

# Canon with a history: the tool as it was, then changed, & then renamed.
canonCommit() { git -C "$WORK/clones/Canon" add -A && git -C "$WORK/clones/Canon" -c user.name=t -c user.email=t@t commit -q -m next; }
makeHistory() {
  makeClones
  git -C "$WORK/clones/Canon" init -q; canonCommit
  printf 'shared tool v1.1.0\n' > "$WORK/clones/Canon/Tools/check.py"; canonCommit
}

makeHistory
expect 0 "drift: an older copy of canon's is behind, & passes" $D "$WORK/clones" "$WORK/manifest.txt"
[ "$(grep -c '^BEHIND' "$WORK/out.txt")" = 2 ] && { echo "PASS  drift: older copies reported BEHIND"; PASS=$((PASS + 1)); } || { echo "FAIL  drift: older copies not reported BEHIND"; FAIL=$((FAIL + 1)); }

makeHistory; printf 'local edit\n' >> "$WORK/clones/AppA/Tools/check.py"
expect 1 "drift: an older copy that was changed fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeHistory; rm -rf "$WORK/clones/Canon/.git"
expect 1 "drift: without canon's history an older copy fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeHistory; git -C "$WORK/clones/Canon" mv Tools/check.py Tools/engine.py; canonCommit; sed -i 's|^shared .*|shared  Tools/engine.py was Tools/check.py|' "$WORK/manifest.txt"
expect 0 "drift: canon's old name is behind until the new one is taken" $D "$WORK/clones" "$WORK/manifest.txt"
printf 'local edit\n' >> "$WORK/clones/AppB/Tools/check.py"
expect 1 "drift: a changed copy under the old name fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; rm "$WORK/clones/AppB/Tools/check.py"
expect 1 "drift: missing copy fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; rm "$WORK/clones/Canon/Tools/check.py"
expect 1 "drift: missing canon copy fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; rm "$WORK/clones/AppB/Documentation/SECURITY.md"
expect 1 "drift: broken link fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; printf 'See [full](../Documentation/SECURITY.md).\n' > "$WORK/clones/AppA/.github/SECURITY.md"
expect 1 "drift: relative link in a policy fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; printf 'See [full](https://github.com/zelon88/AppA/blob/master/Documentation/SECURITY.md).\n' > "$WORK/clones/AppA/.github/SECURITY.md"
expect 1 "drift: policy link pinned to a branch fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; printf 'See [full](https://github.com/zelon88/AppA/blob/HEAD/Documentation/MISSING.md).\n' > "$WORK/clones/AppA/.github/SECURITY.md"
expect 1 "drift: policy link to a missing file fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; rm "$WORK/clones/AppB/.github/SECURITY.md"
expect 1 "drift: missing policy fails" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; printf 'bogus line\n' >> "$WORK/manifest.txt"
expect 2 "drift: unreadable manifest exits 2" $D "$WORK/clones" "$WORK/manifest.txt"

makeClones; rm -rf "$WORK/clones/AppB"
expect 2 "drift: missing clone exits 2" $D "$WORK/clones" "$WORK/manifest.txt"

E="python3 $TOOLS/embargo_check.py"

# Build a records folder holding one clean embargoed stub, so the tests never depend on a live embargo.
makeStub() {
  rm -rf "$WORK/repo"; mkdir -p "$WORK/repo/RECORDS/NCR"
  cat > "$WORK/repo/RECORDS/NCR/NCR-9999.md" <<'STUB'
# NCR-9999

> Embargoed. Details will be published here when the owner releases them.

**ID:** NCR-9999
**Title:** Security finding (embargoed)
**Status:** EMBARGOED
**Opened:** 2026-01-01
**Owner:** Test fixture
**Products:** none
**Private record:** none
**Release condition:** never
**Linked:** none
STUB
}

expect 0 "embargo: this repository passes" $E "$REPO"

makeStub
expect 0 "embargo: a clean stub passes" $E "$WORK/repo"

makeStub; printf 'The attack works by doing X.\n' >> "$WORK/repo/RECORDS/NCR/NCR-9999.md"
expect 1 "embargo: detail in a stub fails" $E "$WORK/repo"

makeStub; printf '**Severity:** Critical\n' >> "$WORK/repo/RECORDS/NCR/NCR-9999.md"
expect 1 "embargo: a field outside the list fails" $E "$WORK/repo"

makeStub; sed -i 's/^# NCR-9999$/# NCR-9999 A descriptive title/' "$WORK/repo/RECORDS/NCR/NCR-9999.md"
expect 1 "embargo: a heading with a title fails" $E "$WORK/repo"

makeStub; sed -i 's/^> Embargoed\..*/> Embargoed. It concerns the sign in page./' "$WORK/repo/RECORDS/NCR/NCR-9999.md"
expect 1 "embargo: text added to the notice fails" $E "$WORK/repo"

rm -rf "$WORK/repo"; mkdir -p "$WORK/repo"
expect 2 "embargo: no RECORDS folder exits 2" $E "$WORK/repo"

L="python3 $TOOLS/link_check.py"

expect 0 "links: this repository passes" $L "$REPO"

rm -rf "$WORK/links"; mkdir -p "$WORK/links/sub"; printf '[gone](missing.md)\n' > "$WORK/links/sub/a.md"
expect 1 "links: a link to nothing fails" $L "$WORK/links"

expect 2 "links: no repository exits 2" $L "$WORK/no-such-folder"

# The gate reads a pull request's tree in a workflow, so these cases run as if outside one.
G="env -u GITHUB_EVENT_PATH python3 $TOOLS/release_gate.py"

# Build a Purple_Team fixture with one passing release record, & a release description.
makeGate() {
  rm -rf "$WORK/pt"; mkdir -p "$WORK/pt/RECORDS/RELEASES" "$WORK/pt/RECORDS/HOLDS"
  printf '# REL\n\n**Result:** PASS\n' > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
  cp "$TOOLS/templates/release_pull_request.md" "$WORK/body.md"
  sed -i 's/^- \[ \]/- [x]/' "$WORK/body.md"
  sed -i 's/^Describe, in your own words.*/Upgraded my bare metal test server from v1.2.2 \& converted ten files of each type./' "$WORK/body.md"
}

makeGate
expect 0 "gate: a passed, accepted release may merge" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeGate; rm "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
expect 1 "gate: no release record fails" $G Prod 1.2.3 --purple-team "$WORK/pt"

makeGate; printf '# REL\n\n**Result:** HOLD\n' > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
expect 1 "gate: a HOLD result fails" $G Prod 1.2.3 --purple-team "$WORK/pt"

makeGate; printf '# REL\n\n**Result:** HOLD\n\n## Re-inspection\n\n**Result:** PASS\n' > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
expect 0 "gate: a record held, then passed on re-inspection, may merge" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeGate; printf '# REL\n\n**Result:** PASS\n\n## Re-inspection\n\n**Result:** HOLD\n' > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
expect 1 "gate: a record passed, then held on re-inspection, fails" $G Prod 1.2.3 --purple-team "$WORK/pt"

makeGate; printf '# HOLD-0001\n\n**Status:** OPEN\n**Product:** Prod v1.2.3\n' > "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
expect 1 "gate: an open hold fails" $G Prod 1.2.3 --purple-team "$WORK/pt"

# A record that says HOLD, with a hold the Owner released by a concession that names the commit it holds.
makeConceded() {
  makeGate
  printf '# REL\n\n**Result:** PASS\n\n## Re-inspection\n\n**Result:** HOLD, on commit `abcdef1`\n' > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
  printf '# HOLD-0001\n\n**Status:** RELEASED: CONCESSION\n**Product:** Prod v1.2.3\n\n- **By correction:** not used.\n- **By concession:** `abcdef1` goes out as it is, because it is no worse than the release before it. A Owner, 2026-01-01.\n' > "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
  printf '\nHOLD-0001 is released by concession.\n' >> "$WORK/body.md"
}

makeConceded
expect 0 "gate: a held record goes out by the Owner's written concession" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeConceded; sed -i 's/RELEASED: CONCESSION/RELEASED: CORRECTED/' "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
expect 1 "gate: a held record whose hold says corrected still needs a PASS" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeConceded; sed -i 's/^- \*\*By concession:\*\*.*/- **By concession:**/' "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
expect 1 "gate: a concession without a reason fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeConceded; sed -i 's/`abcdef1`/`1234567`/' "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
expect 1 "gate: a concession for an earlier commit fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeConceded; sed -i 's/Prod v1.2.3/Prod v1.2.2/' "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
expect 1 "gate: a concession for another version fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeConceded; sed -i '/HOLD-0001/d' "$WORK/body.md"
expect 1 "gate: a description that does not name the concession fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeConceded; printf '# HOLD-0002\n\n**Status:** OPEN\n**Product:** Prod v1.2.3\n' > "$WORK/pt/RECORDS/HOLDS/HOLD-0002.md"
expect 1 "gate: a concession does not lift another open hold" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeGate; sed -i '0,/^- \[x\]/s//- [ ]/' "$WORK/body.md"
expect 1 "gate: an unticked box fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeGate; cp "$TOOLS/templates/release_pull_request.md" "$WORK/body.md"; sed -i 's/^- \[ \]/- [x]/' "$WORK/body.md"
expect 1 "gate: template text as acceptance fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeGate
expect 2 "gate: a bad version exits 2" $G Prod banana --purple-team "$WORK/pt"

makeGate; printf '# HOLD-0001\n\n**Status:** OPEN\n**Product:** Prod v1.2.3r, its final\n' > "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
expect 1 "gate: an open hold that marks its version, v1.2.3r, fails" $G Prod 1.2.3 --purple-team "$WORK/pt"

makeGate; printf '# HOLD-0001\n\n**Status:** OPEN\n**Product:** Prod v11.2.3\n' > "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
expect 0 "gate: an open hold on v11.2.3 lets v1.2.3 merge" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeGate; printf '# HOLD-0001\n\n**Status:** OPEN\n**Product:** Prod v1.2.3.4\n' > "$WORK/pt/RECORDS/HOLDS/HOLD-0001.md"
expect 0 "gate: an open hold on v1.2.3.4 lets v1.2.3 merge" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

# The tree a pull request carries is the one the record's last decision judged.
TA=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa; TB=bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
makeTree() {
  makeGate
  printf '# REL\n\n**Product:** Prod v1.2.3, tree `%s`\n\n**Result:** PASS\n' "$TA" > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
}
makeTree
expect 0 "gate: a pull request carrying the tree the record passed may merge" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt" --tree "$TA"

makeTree
expect 1 "gate: a pull request carrying another tree fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt" --tree "$TB"

makeGate; printf '# REL\n\n**Product:** Prod v1.2.3, tree `%s`\n\n**Result:** HOLD\n\n## Re-inspection\n\n**Result:** PASS, on tree `%s`\n' "$TB" "$TA" > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
expect 1 "gate: the tree a record held, & did not pass, fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt" --tree "$TB"
expect 0 "gate: the tree a record passed on re-inspection may merge" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt" --tree "$TA"

makeTree
expect 2 "gate: a tree that is not 40 characters exits 2" $G Prod 1.2.3 --purple-team "$WORK/pt" --tree aaaaaaa

# In a release pull request's workflow it reads the tree of GitHub's test merge, from a stand-in here.
makeServer() {
  makeTree
  rm -rf "$WORK/srv"; mkdir -p "$WORK/srv/x/prod"; printf 'a\n' > "$WORK/srv/x/prod/a"
  git -C "$WORK/srv/x/prod" init -q && git -C "$WORK/srv/x/prod" add a && git -C "$WORK/srv/x/prod" -c user.name=t -c user.email=t@t commit -q -m one
  git -C "$WORK/srv/x/prod" update-ref refs/pull/7/merge HEAD
  printf '{"pull_request": {"number": %s}, "repository": {"full_name": "x/prod"}}' "$1" > "$WORK/event.json"
  printf '# REL\n\n**Product:** Prod v1.2.3, tree `%s`\n\n**Result:** PASS\n' "$(git -C "$WORK/srv/x/prod" rev-parse HEAD^{tree})" > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
}
W="env GITHUB_EVENT_PATH=$WORK/event.json GITHUB_SERVER_URL=file://$WORK/srv python3 $TOOLS/release_gate.py"
makeServer 7
expect 0 "gate: in the workflow, the test merge's tree is the one the record passed" $W Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeServer 7; printf '# REL\n\n**Product:** Prod v1.2.3, tree `%s`\n\n**Result:** PASS\n' "$TA" > "$WORK/pt/RECORDS/RELEASES/REL-Prod-v1.2.3.md"
expect 1 "gate: in the workflow, a test merge with another tree fails" $W Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeServer 8
expect 2 "gate: in the workflow, a test merge it cannot read exits 2" $W Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

R="python3 $TOOLS/record_check.py"

# Build a records repository with one committed record, so each case changes it & commits again.
makeRecords() {
  rm -rf "$WORK/rec"; mkdir -p "$WORK/rec/RECORDS/NCR"
  printf '# NCR-0001 First finding\n\n**ID:** NCR-0001\n**Title:** First finding\n**Status:** OPEN\n**Opened:** 2026-01-01\n' > "$WORK/rec/RECORDS/NCR/NCR-0001.md"
  printf '# NCR-0002\n\n**ID:** NCR-0002\n**Title:** Security finding (embargoed)\n**Status:** EMBARGOED\n**Opened:** 2026-01-02\n' > "$WORK/rec/RECORDS/NCR/NCR-0002.md"
  git -C "$WORK/rec" init -q && git -C "$WORK/rec" add -A && git -C "$WORK/rec" -c user.name=t -c user.email=t@t commit -q -m first
}
commitRecords() { git -C "$WORK/rec" add -A && git -C "$WORK/rec" -c user.name=t -c user.email=t@t commit -q -m next; }

expect 0 "records: this repository passes" $R "$REPO"

makeRecords; printf '\n## Notes\n\nA dated note.\n' >> "$WORK/rec/RECORDS/NCR/NCR-0001.md"; sed -i 's/OPEN/CLOSED/' "$WORK/rec/RECORDS/NCR/NCR-0001.md"; commitRecords
expect 0 "records: a note & a new status pass" $R "$WORK/rec"

makeRecords; printf '# NCR-0001 Another finding\n\n**ID:** NCR-0001\n**Title:** Another finding\n**Status:** OPEN\n**Opened:** 2026-01-05\n' > "$WORK/rec/RECORDS/NCR/NCR-0001.md"; commitRecords
expect 1 "records: a record written over under its own number fails" $R "$WORK/rec"

makeRecords; sed -i 's/^\*\*Opened:\*\* .*/**Opened:** 2026-02-02/' "$WORK/rec/RECORDS/NCR/NCR-0001.md"; commitRecords
expect 1 "records: a changed opened date fails" $R "$WORK/rec"

makeRecords; printf '# NCR-0001 A second record\n\n**ID:** NCR-0001\n**Title:** A second record\n**Opened:** 2026-01-09\n' > "$WORK/rec/RECORDS/NCR/NCR-0001_SECOND.md"; commitRecords
expect 1 "records: an ID used twice fails" $R "$WORK/rec"

makeRecords; printf '# NCR-0001 Misfiled\n\n**ID:** NCR-0001\n**Title:** Misfiled\n**Opened:** 2026-01-09\n' > "$WORK/rec/RECORDS/NCR/NCR-0003.md"; git -C "$WORK/rec" rm -q RECORDS/NCR/NCR-0001.md; commitRecords
expect 1 "records: a file named for another ID fails" $R "$WORK/rec"

makeRecords; printf '# NCR-0002 The published title\n\n**ID:** NCR-0002\n**Title:** The published title\n**Status:** CLOSED\n**Opened:** 2026-01-02\n' > "$WORK/rec/RECORDS/NCR/NCR-0002.md"; commitRecords
expect 0 "records: a stub published in full passes" $R "$WORK/rec"

makeRecords; sed -i 's/^\*\*Opened:\*\* .*/**Opened:** 2026-03-03/' "$WORK/rec/RECORDS/NCR/NCR-0002.md"; commitRecords
expect 1 "records: a stub's opened date changed fails" $R "$WORK/rec"

makeRecords; git -C "$WORK/rec" clone -q --depth 1 "file://$WORK/rec" "$WORK/rec-shallow"
expect 2 "records: a shallow history exits 2" $R "$WORK/rec-shallow"
rm -rf "$WORK/rec-shallow"

P="python3 $TOOLS/publish_check.py"

# Save Docker Hub's & GitHub's answers as they stood on 2026-12-18, when v4.4.7 was tagged & never published.
makePublish() {
  rm -rf "$WORK/pub"; mkdir -p "$WORK/pub/HRConvert2"
  printf '{"tag_name": "v4.4.7", "published_at": "2026-12-18T09:06:57Z"}\n' > "$WORK/pub/HRConvert2/release.json"
  printf '{"name": "latest", "digest": "sha256:40610456368c539bf6606f6fee901eabc59ab34342f3795e04a03b82c2eafe54"}\n' > "$WORK/pub/HRConvert2/latest.json"
}

makePublish
expect 1 "publish: the release Docker Hub never got fails" $P --from "$WORK/pub" --now 2026-12-18T17:46:00Z

makePublish
expect 0 "publish: a release still within its grace period waits" $P --from "$WORK/pub" --now 2026-12-18T10:00:00Z

makePublish; printf '{"name": "v4.4.7", "digest": "sha256:aaaa"}\n' > "$WORK/pub/HRConvert2/v4.4.7.json"
expect 1 "publish: a release that is not latest fails" $P --from "$WORK/pub" --now 2026-12-19T12:00:00Z

makePublish; printf '{"name": "v4.4.7", "digest": "sha256:aaaa"}\n' > "$WORK/pub/HRConvert2/v4.4.7.json"; printf '{"name": "latest", "digest": "sha256:aaaa"}\n' > "$WORK/pub/HRConvert2/latest.json"
expect 0 "publish: a release that is latest passes" $P --from "$WORK/pub" --now 2026-12-19T12:00:00Z

makePublish; printf '{"tag_name": "v4.4.7", "published_at": ' > "$WORK/pub/HRConvert2/release.json"
expect 2 "publish: an answer it cannot read exits 2" $P --from "$WORK/pub"

A="python3 $TOOLS/approval_check.py --register $WORK/appr/register"
RECORD="$WORK/appr/tree/Resources/Pipelines/Scan/DEPENDENCY_APPROVALS.txt"
ENTRY="$WORK/appr/register/DR-Tool.md"

# Run a command, & compare its exit code & one thing it says with what is expected, so a case cannot fail for another reason.
expectSaying() {
  local want="$1" name="$2" words="$3"; shift 3
  "$@" > "$WORK/out.txt" 2>&1
  local got=$?
  if [ "$got" = "$want" ] && grep -q -F -- "$words" "$WORK/out.txt"; then
    echo "PASS  $name (exit $got)"; PASS=$((PASS + 1))
  else
    echo "FAIL  $name (wanted $want saying \"$words\", got $got)"; sed 's/^/      /' "$WORK/out.txt"; FAIL=$((FAIL + 1))
  fi
}

# Build a product that ships one approved dependency & one not yet audited, & the register it was filled from.
makeApprovals() {
  rm -rf "$WORK/appr"; mkdir -p "$WORK/appr/register" "$WORK/appr/tree/Resources/Pipelines/Scan" "$WORK/appr/tree/Resources/Contract" "$WORK/appr/tree/Documentation/Build"
  cat > "$WORK/appr/tree/Resources/Contract/depends.php" <<'EOT'
<?php
$Depends = array(
  array('Name' => 'Tool', 'Binary' => 'tool', 'Type' => 'source', 'MinimumVersion' => '1.0', 'MaximumVersion' => '2.0',
    'BuildCommand' => 'bash '.escapeshellarg('build-tool.sh'), 'Purpose' => 'Scans.'),
  array('Name' => 'Other', 'Binary' => 'other', 'Type' => 'apt', 'MinimumVersion' => '', 'Purpose' => 'Waits.'));
EOT
  cat > "$WORK/appr/tree/protectCore.php" <<'EOT'
<?php
function getSandboxProfiles() {
  $SandboxProfiles = array();
  $SandboxProfiles = array(
    'tool' => array('OperationType' => 'Scan', 'RequireSandbox' => TRUE, 'Reason' => 'It reads what a user sends.'));
  return $SandboxProfiles; }
EOT
  printf '#!/bin/bash\n# / bisect.sh is only named here.\nTOOL_COMMIT="aaaa"\n' > "$WORK/appr/tree/Documentation/Build/build-tool.sh"
  python3 - "$TOOLS" "$WORK/appr" <<'EOT'
import sys
sys.path.insert(0, sys.argv[1])
sys.dont_write_bytecode = True
import approval_check as check
root, rule = sys.argv[2], '-' * 40
def section(name, status, approved, expires, answer):
  field = lambda label, value: '    ' + label.ljust(46) + value
  return [rule, '--' + name + '--', '', '  Approval record', field('Status', status), field('Approved on', approved), field('Expires on', expires), '',
          '  Manifest facts, read from Resources/Contract/depends.php', field('Binary', name.lower()), field('Minimum version', '1.0'), field('Purpose', 'Scans.'), '',
          '  Audit answers. Every one is a judgement a person records here.', field('1a Security design is amenable to ours', answer), ' ' * 50 + 'It runs over a second line.', rule, '']
lines = [rule, '--About This Record--', '', 'What it covers.', rule, ''] + section('Tool', 'ADOPTED', '12/10/2026', '01/01/2028', 'Yes.') + section('Other', 'NOT YET AUDITED', 'NOT YET AUDITED', 'NOT YET AUDITED', 'NOT YET ANSWERED')
path = root + '/tree/Resources/Pipelines/Scan/DEPENDENCY_APPROVALS.txt'
check.writeText(path, '\n'.join(lines))
lines, sections = check.readRecord(path)
text = check.sectionText(lines, sections['Tool'])
facts = check.readFacts(root + '/tree', check.readManifest(root + '/tree'), check.readProfiles(root + '/tree'), lines, sections['Tool'], 'Tool', ['tool'])
check.writeText(root + '/register/DR-Tool.md', '\n'.join(['# DR-Tool', '', '**ID:** DR-Tool', '**Dependency:** Tool', '', '## Approval 2', '',
  '| Product | Records | Standing | Facts of its own | How it was judged |', '| :--- | :--- | :--- | :--- | :--- |', '| HRProtect | Scan | AUDITED | – | – |', '',
  '```text', check.renderFacts(facts), '```', '', '```text', text, '```', '', '## History', '', '| Approval | Approved on | Expires on | Text | State |', '| :--- | :--- | :--- | :--- | :--- |',
  '| 1 | 11/04/2026 | 01/01/2099 | `' + check.digest(text.replace('Yes.', 'Yes, once.')) + '` | SUPERSEDED by 2 |', '| 2 | 12/10/2026 | 01/01/2028 | `' + check.digest(text) + '` | CURRENT |', '']))
check.writeText(root + '/register/README.md', '# Register\n\n' + check.INDEX_START + '\n' + check.INDEX_END + '\n\n## Not yet audited\n\n| Dependency | HRProtect |\n| :--- | :---: |\n| Other | 1 |\n')
EOT
  $A --index > /dev/null
}

makeApprovals
expectSaying 0 "approvals: a sound register passes" "0 failure(s)" $A
expectSaying 0 "approvals: a product that ships what the register holds passes" "1 OK, 0 BEHIND, 0 OUTSIDE, 1 OPEN, 0 FAIL" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i 's/     Yes\.$/     Yes, always./' "$ENTRY"
expectSaying 1 "approvals: a text changed under its number fails" "A new text is a new approval" $A

makeApprovals; sed -i 's|01/01/2028|06/01/2028|' "$ENTRY"
expectSaying 1 "approvals: an expiry that is not a 1 January fails" "no later than 01/01/2028" $A

makeApprovals; sed -i 's|01/01/2028|01/01/2029|' "$ENTRY"
expectSaying 1 "approvals: an expiry past the season's fails" "no later than 01/01/2028" $A

makeApprovals; sed -i 's/     01\/01\/2028$/     NOT APPLICABLE/' "$ENTRY"
expectSaying 1 "approvals: an adopted dependency that never expires fails" "which is not a date" $A

makeApprovals; sed -i 's/^| HRProtect | Scan | AUDITED.*$/&\n&/' "$ENTRY"
expectSaying 1 "approvals: a section covered twice fails" "already covers" $A

makeApprovals; sed -i 's/| AUDITED |/| JUDGED |/' "$ENTRY"
expectSaying 1 "approvals: a judgement with no evidence fails" "does not say how it was judged" $A

makeApprovals; sed -i 's/| AUDITED |/| APPROVED |/' "$ENTRY"
expectSaying 1 "approvals: an unknown standing fails" "which is none of" $A

makeApprovals; sed -i 's/| 2 | 12\/10\/2026 |/| 3 | 12\/10\/2026 |/' "$ENTRY"
expectSaying 1 "approvals: an approval its History does not hold fails" "has no line in its History" $A

makeApprovals; sed -i 's/^| \[Tool\].*$/| [Tool](DR-Tool.md) | 1 | 01\/01\/2027 | – | – | – | AUDITED 1 |/' "$WORK/appr/register/README.md"
expectSaying 1 "approvals: a stale index fails" "Its index is not the register's" $A

makeApprovals; sed -i 's/     Yes\.$/     Yes, trust me./' "$RECORD"
expectSaying 1 "approvals: an answer changed in the product fails" "Reads as no approval the register has given" $A HRProtect "$WORK/appr/tree"
expectSaying 0 "approvals: --fill puts the register's answer back" "Filled 1 section(s)" $A HRProtect "$WORK/appr/tree" --fill

makeApprovals; sed -i 's/     Yes\.$/     Yes, once./' "$RECORD"
expectSaying 0 "approvals: an older approval still in date is BEHIND" "Holds approval 1" $A HRProtect "$WORK/appr/tree"
sed -i 's|01/01/2099|01/01/2026|' "$ENTRY"
expectSaying 1 "approvals: an older approval past its date fails" "Reads as no approval the register has given" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i '0,/^    Minimum version  *1\.0$/s/1\.0$/0.9/' "$RECORD"
expectSaying 1 "approvals: a minimum version the approval never saw fails" 'its Minimum version is "0.9"' $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i "s/'MaximumVersion' => '2.0'/'MaximumVersion' => '9.0'/" "$WORK/appr/tree/Resources/Contract/depends.php"
expectSaying 1 "approvals: a maximum version only the manifest holds fails" 'its Maximum version is "9.0"' $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i "s/'bash '/'sh '/" "$WORK/appr/tree/Resources/Contract/depends.php"
expectSaying 1 "approvals: a new way of building fails" "its Build is" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i 's/aaaa/bbbb/' "$WORK/appr/tree/Documentation/Build/build-tool.sh"
expectSaying 1 "approvals: a build script that moved its pin fails" "its Build files is" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i "s/'RequireSandbox' => TRUE, //" "$WORK/appr/tree/protectCore.php"
expectSaying 1 "approvals: a sandbox profile that lost RequireSandbox fails" "its Sandbox profile is" $A HRProtect "$WORK/appr/tree"
sed -i 's/     Yes\.$/     No./' "$RECORD"; cp "$RECORD" "$WORK/appr/before.txt"
expectSaying 1 "approvals: --fill leaves a section whose facts differ" "Filled 0 section(s)" $A HRProtect "$WORK/appr/tree" --fill
expect 0 "approvals: & changes nothing in it" cmp "$RECORD" "$WORK/appr/before.txt"

makeApprovals; sed -i 's/It reads what a user sends/It reads an upload/; s/$SandboxProfiles = array($/&\n    \/\/ \/ A comment./' "$WORK/appr/tree/protectCore.php"
expectSaying 0 "approvals: a Reason or a comment reworded passes" "1 OK" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i "s/^\$Depends = array($/&\n  \/\/ \/ array('Name' => 'Tool', 'MaximumVersion' => '9.0')/" "$WORK/appr/tree/Resources/Contract/depends.php"
expectSaying 0 "approvals: an old entry left in a comment is not read" "1 OK" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i 's/| – | – |$/| Sandbox profile: tool none | It never runs it |/' "$ENTRY"; sed -i "s/'tool' => array/'renamed' => array/" "$WORK/appr/tree/protectCore.php"
expectSaying 0 "approvals: a difference the register records passes" "1 OK" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i 's/| Scan | AUDITED | – | – |/| Scan | OUTSIDE | – | It runs another build |/' "$ENTRY"
expectSaying 0 "approvals: a declared OUTSIDE is told & does not fail" "It runs another build" $A HRProtect "$WORK/appr/tree"
sed -i 's/     Yes\.$/     No./' "$RECORD"
expectSaying 0 "approvals: --fill writes no approval that is OUTSIDE" "Filled 0 section(s)" $A HRProtect "$WORK/appr/tree" --fill

makeApprovals; sed -i 's/^| HRProtect | Scan |/| HRProtect | Other |/' "$ENTRY"
expectSaying 1 "approvals: an approval whose scope does not name the record fails" "the register covers it with no approval" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i '/^| Other |/d' "$WORK/appr/register/README.md"
expectSaying 1 "approvals: a dependency in no list fails" "Is in no list of the register" $A HRProtect "$WORK/appr/tree"

makeApprovals; sed -i 's/     Yes\.$/     No./' "$RECORD"; cp "$RECORD" "$WORK/appr/before.txt"
expectSaying 2 "approvals: an argument it does not know is refused" "Nothing was written" $A HRProtect "$WORK/appr/tree" --fil
expectSaying 2 "approvals: --help writes nothing" "Nothing was written" $A --help
expect 0 "approvals: & the record is as it was" cmp "$RECORD" "$WORK/appr/before.txt"
expectSaying 2 "approvals: a tree with no record exits 2" "holds no dependency approval record" $A HRProtect "$WORK/appr/register"

# A product's repository, whose first commit is what people run & whose working copy is still the same.
makeProduct() {
  rm -rf "$WORK/product"
  mkdir -p "$WORK/product/Resources/Pipelines/Model" "$WORK/product/Documentation/Build/Tests" "$WORK/product/UI/Default"
  printf '<?php\n// v1.0.0.\n$Answer = 42;\n' > "$WORK/product/Resources/core.php"
  printf '<?php\n// v1.0.0.\n$Setting = 1;\n' > "$WORK/product/Resources/config.php"
  printf 'Model : APPROVED\n' > "$WORK/product/Resources/Pipelines/Model/DEPENDENCY_APPROVALS.txt"
  printf '# Product\nIt runs on Debian.\n' > "$WORK/product/README.md"
  printf 'COMMIT 01/01/2026\n' > "$WORK/product/Documentation/CHANGELOG.txt"
  printf '<?php\n// v1.0.0.\n' > "$WORK/product/Documentation/Build/Tests/test_core-cli.php"
  printf 'F01 planted\n' > "$WORK/product/Documentation/Build/faults.txt"
  printf '<p>Hello</p>\n' > "$WORK/product/UI/Default/page.php"
  printf 'data\n' > "$WORK/product/Resources/thing.bin"
  git -C "$WORK/product" init -q && commitProduct first
}
commitProduct() { git -C "$WORK/product" add -A && git -C "$WORK/product" -c user.name=t -c user.email=t@example.invalid commit -q --allow-empty -m "$1"; }
S="python3 $TOOLS/inspection_scope.py $WORK/product HEAD~1 HEAD"

makeProduct; printf 'It runs on Ubuntu too.\n' >> "$WORK/product/README.md"; commitProduct words
expectSaying 0 "scope: a document alone goes to the Inspector who held it" "WORDS ALONE. The Inspector who held it" $S --held

makeProduct; sed -i 's/^\/\/ v1.0.0./\/\/ v1.0.0. The answer./' "$WORK/product/Resources/core.php"; commitProduct comment
expectSaying 0 "scope: a comment alone is words" "WORDS ALONE. The Inspector who held it" $S --held

makeProduct; sed -i 's/42/43/' "$WORK/product/Resources/core.php"; commitProduct code
expectSaying 0 "scope: a line of code goes back to the Inspector" "CODE. The Inspector" $S --held
expectSaying 0 "scope: a file no changelog line names is listed" "new lines: 1" $S
expectSaying 0 "scope: & its stamp, which did not move" "v1.0.0, not moved" $S

makeProduct; sed -i 's/42/43/' "$WORK/product/Resources/core.php"; printf 'It runs on Ubuntu too.\n' >> "$WORK/product/README.md"; commitProduct both
expectSaying 0 "scope: one line of code beside a document is still code" "CODE. The Inspector" $S --held

makeProduct; printf '// One more check.\necho 1;\n' >> "$WORK/product/Documentation/Build/Tests/test_core-cli.php"; commitProduct test
expectSaying 0 "scope: a test alone is looked at alone" "A TOOL. The Inspector" $S --held

makeProduct; printf 'F02 planted\n' >> "$WORK/product/Documentation/Build/faults.txt"; commitProduct faults
expectSaying 0 "scope: a list of faults is a tool, though it is a text file" "A TOOL. The Inspector" $S --held

makeProduct; sed -i 's/APPROVED/UNAPPROVED/' "$WORK/product/Resources/Pipelines/Model/DEPENDENCY_APPROVALS.txt"; commitProduct approval
expectSaying 0 "scope: an approval is no document, though it is a text file" "APPROVALS. The Inspector who held it" $S --held

makeProduct; sed -i 's/APPROVED/UNAPPROVED/' "$WORK/product/Resources/Pipelines/Model/DEPENDENCY_APPROVALS.txt"; sed -i 's/42/43/' "$WORK/product/Resources/core.php"; commitProduct approval
expectSaying 0 "scope: an approval beside a line of code is code" "CODE. The Inspector" $S --held

makeProduct; printf '$Another = 2;\n' >> "$WORK/product/Resources/config.php"; commitProduct setting
expectSaying 0 "scope: a new setting sends the install & the upgrade first" "What installs or updates changed" $S

makeProduct; printf '<p>Again</p>\n' >> "$WORK/product/UI/Default/page.php"; commitProduct page
expectSaying 0 "scope: a page asks for the browser" "browser & HTML checks" $S

makeProduct; mkdir -p "$WORK/product/Resources/Engine/Cores"; printf '<?php\n$Key = 1;\n' > "$WORK/product/Resources/Engine/Cores/authenticationCore.php"; commitProduct signin
expectSaying 0 "scope: what signs a user in asks for the browser too" "the registered browser checks, because" $S

makeProduct; printf 'more\n' >> "$WORK/product/Resources/thing.bin"; commitProduct unknown
expectSaying 0 "scope: a file it cannot sort is code" "CODE. The Inspector" $S --held

makeProduct; commitProduct nothing
expectSaying 0 "scope: nothing changed is nothing to look at" "Nothing changed. There" $S --held
expectSaying 2 "scope: a commit there is none of exits 2" "inspection_scope:" python3 "$TOOLS/inspection_scope.py" "$WORK/product" v9.9.9 HEAD
expect 2 "scope: an argument it does not know is refused" $S --hold

# A copy of this repository's documents, whole & in order.
makeDocuments() {
  rm -rf "$WORK/docs"; mkdir -p "$WORK/docs"
  (cd "$REPO" && cp -r QUALITY_MANUAL.md SOP WI CONTROLS REGISTERS WORK_ORDERS ASPIRATIONS MEETINGS "$WORK/docs/")
}
M="python3 $TOOLS/document_check.py"

makeDocuments
expectSaying 0 "documents: this repository's own are in order" ", 0 failure(s)." $M "$WORK/docs"

makeDocuments; sed -i 's/^\*\*Status:\*\* EFFECTIVE/**Status:** DRAFT/' "$WORK/docs/SOP/SOP-005_RELEASE.md"
expectSaying 1 "documents: a status the register does not have fails" "Says SOP-005 is EFFECTIVE. Its own header says DRAFT" $M "$WORK/docs"

makeDocuments; mv "$WORK/docs/SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md" "$WORK/docs/WI/"
expectSaying 1 "documents: a procedure in the instructions' folder fails" "A document in WI has one that begins WI-" $M "$WORK/docs"

makeDocuments; mv "$WORK/docs/SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md" "$WORK/docs/SOP/SOP-009_PLANNING.md"
expectSaying 1 "documents: a file named for another ID fails" "Is named for another ID than its own, SOP-006" $M "$WORK/docs"

makeDocuments; cp "$WORK/docs/SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md" "$WORK/docs/SOP/SOP-006_AGAIN.md"
expectSaying 1 "documents: one ID on two files fails" "A number is never used twice" $M "$WORK/docs"

makeDocuments; sed -i '/^\*\*Effective:\*\*/d' "$WORK/docs/SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md"
expectSaying 1 "documents: one in force that does not say since when fails" "does not say since when" $M "$WORK/docs"

makeDocuments; sed -i 's/^\*\*Status:\*\* EFFECTIVE/**Status:** SUPERSEDED/' "$WORK/docs/SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md"
expectSaying 1 "documents: one superseded by nothing fails" "links to nothing that replaces it" $M "$WORK/docs"

makeDocuments; sed -i 's/^\*\*Status:\*\* .*/**Status:** ALMOST/' "$WORK/docs/WORK_ORDERS/WO-0004"_*.md
expectSaying 1 "documents: a status its kind does not use fails" 'Its Status is "ALMOST"' $M "$WORK/docs"

makeDocuments; sed -i '/^| \[SOP-008\]/d' "$WORK/docs/REGISTERS/DOCUMENT_REGISTER.md"
expectSaying 1 "documents: one the register leaves out fails" "Does not list SOP-008" $M "$WORK/docs"

makeDocuments; printf '| [SOP-099](../SOP/SOP-099_NONE.md) | Not there | EFFECTIVE |\n' >> "$WORK/docs/REGISTERS/DOCUMENT_REGISTER.md"
expectSaying 1 "documents: one the register invents fails" "no such document is there" $M "$WORK/docs"

makeDocuments; sed -i 's/| READY |$/| DONE |/' "$WORK/docs/WORK_ORDERS/README.md"
expectSaying 1 "documents: an order the README calls done, & is not, fails" "Its own header says READY" $M "$WORK/docs"

expectSaying 2 "documents: a folder that is not this repository exits 2" "name the root of this repository" $M "$WORK/product"

# weekly_lists.py: each Monday list fills when its fault is planted, & a tree with nothing to say lists nothing.
WL="python3 $TOOLS/weekly_lists.py"
DAY="2026-12-30"
makeWeekly() {
  rm -rf "$WORK/weekly"
  mkdir -p "$WORK/weekly/RECORDS/NCR" "$WORK/weekly/RECORDS/HOLDS" "$WORK/weekly/RECORDS/CAPA" "$WORK/weekly/RECORDS/RELEASES" \
    "$WORK/weekly/WORK_ORDERS" "$WORK/weekly/ASPIRATIONS" "$WORK/weekly/REGISTERS/TOOLS"
  cat > "$WORK/weekly/RECORDS/NCR/NCR-0001.md" <<'EOF'
# NCR-0001 A fault

**ID:** NCR-0001
**Status:** OPEN
**Opened:** 2026-12-20

## Correction

Not yet ordered.

2026-12-28, recorded by the Quality Manager. **v1.0.1 takes it.**
EOF
  cat > "$WORK/weekly/WORK_ORDERS/WO-0001_NEXT.md" <<'EOF'
# WO-0001 The next version

**ID:** WO-0001
**Status:** IN PROGRESS

2026-12-29, recorded by the Quality Manager. Handed to a chat.
EOF
  cat > "$WORK/weekly/RECORDS/RELEASES/REL-App-v1.0.0.md" <<'EOF'
# REL-App-v1.0.0 Release record

**Result:** HOLD, [HOLD-0001](../HOLDS/HOLD-0001.md)
**Result:** PASS, on re-inspection
EOF
  cat > "$WORK/weekly/RECORDS/HOLDS/HOLD-0001.md" <<'EOF'
# HOLD-0001 Held

**Status:** RELEASED: CORRECTED
**Product:** App v1.0.0: its first final
EOF
  printf '| ID | Tool | Kind | Status | Expires |\n| :--- | :--- | :--- | :--- | :--- |\n| T-APP-001 | `check.py` | Checker | CALIBRATED | 2028-01-01 |\n' > "$WORK/weekly/REGISTERS/TOOLS/TR-App.md"
  printf 'App v1.0.0\n' > "$WORK/weekly/tags.txt"
}
weekly() { $WL "$WORK/weekly" --today "$DAY" --tags "$WORK/weekly/tags.txt"; }

makeWeekly
expectSaying 0 "weekly: a tree with nothing to say lists nothing" "Waiting on the Owner: 0" weekly

makeWeekly; printf '\n2026-12-29, recorded by the Quality Manager. Which version takes it is the Owner'"'"'s to say.\n' >> "$WORK/weekly/RECORDS/NCR/NCR-0001.md"
expectSaying 1 "weekly: a record whose last word leaves it to the Owner is listed" "| NCR-0001 | NCR | OPEN | Which version takes it" weekly

printf '\n2026-12-30, recorded by the Quality Manager. **v1.0.1 takes it,** by the Owner'"'"'s word.\n' >> "$WORK/weekly/RECORDS/NCR/NCR-0001.md"
expectSaying 0 "weekly: the Owner's word written after it takes the record off the list" "Waiting on the Owner: 0" weekly

makeWeekly; printf '**Answers:** what waits for the Owner unseen\n' >> "$WORK/weekly/WORK_ORDERS/WO-0001_NEXT.md"
expectSaying 0 "weekly: a header's field that names the Owner is not read as waiting" "Waiting on the Owner: 0" weekly

makeWeekly; sed -i 's/^2026-12-28,/2026-12-01,/; s/^\*\*Opened:\*\* 2026-12-20/**Opened:** 2026-11-20/' "$WORK/weekly/RECORDS/NCR/NCR-0001.md"
expectSaying 1 "weekly: an open NCR with no dated note for 14 days is listed" "| NCR-0001 | NCR | OPEN | 2026-12-01 | 29 |" weekly

makeWeekly; sed -i 's/^2026-12-29,/2026-12-10,/' "$WORK/weekly/WORK_ORDERS/WO-0001_NEXT.md"
expectSaying 1 "weekly: a work order in progress with no dated note for 14 days is listed" "| WO-0001 | Work order | IN PROGRESS | 2026-12-10 | 20 |" weekly

makeWeekly; sed -i 's/| CALIBRATED | 2028-01-01 |/| CALIBRATED | 2027-01-20 |/' "$WORK/weekly/REGISTERS/TOOLS/TR-App.md"
expectSaying 1 "weekly: a calibration that expires within 60 days is listed" "| T-APP-001 | TR-App | CALIBRATED | 2027-01-20 |" weekly

makeWeekly; printf 'App v1.0.1\n' >> "$WORK/weekly/tags.txt"
expectSaying 1 "weekly: a tag no release record passes is listed" "| App | v1.0.1 | tagged, & no release record passes it" weekly

makeWeekly; sed -i '/^\*\*Result:\*\* PASS/d' "$WORK/weekly/RECORDS/RELEASES/REL-App-v1.0.0.md"; sed -i 's/RELEASED: CORRECTED/OPEN/' "$WORK/weekly/RECORDS/HOLDS/HOLD-0001.md"
expectSaying 1 "weekly: a tag whose record holds it, & whose hold is open, is listed" "| App | v1.0.0 | tagged, & no release record passes it" weekly

makeWeekly; sed -i '/^\*\*Result:\*\* PASS/d' "$WORK/weekly/RECORDS/RELEASES/REL-App-v1.0.0.md"
expectSaying 0 "weekly: a tag whose hold was released counts as passed" "Tags & release records that do not match: 0" weekly

makeWeekly; : > "$WORK/weekly/tags.txt"
expectSaying 1 "weekly: a passed release with no tag is listed" "| App | v1.0.0 | it passed, & it has no tag" weekly

printf '\n2026-12-29, recorded by the Quality Manager. The Owner plans no tag for v1.0.0.\n' >> "$WORK/weekly/RECORDS/RELEASES/REL-App-v1.0.0.md"
expectSaying 0 "weekly: a record that says why it has no tag is not listed" "Tags & release records that do not match: 0" weekly

makeWeekly; : > "$WORK/weekly/tags.txt"; mkdir -p "$WORK/weekly/MEETINGS"
printf '# MN-0001 A meeting\n\n1. App: v1.0.0'"'"'s tag is superseded by v1.0.1'"'"'s.\n' > "$WORK/weekly/MEETINGS/MN-0001.md"
expectSaying 0 "weekly: a meeting that names the product & says why explains a missing tag" "Tags & release records that do not match: 0" weekly

sed -i 's/App: /Other: /' "$WORK/weekly/MEETINGS/MN-0001.md"
expectSaying 1 "weekly: words about another product's version explain nothing" "| App | v1.0.0 | it passed, & it has no tag" weekly

makeWeekly; mkdir -p "$WORK/weekly/RECORDS/AUDITS"
cat > "$WORK/weekly/RECORDS/AUDITS/AUD-0001_A_LOOK.md" <<'EOF'
# AUD-0001 A look at something

**ID:** AUD-0001
**Status:** OPEN
**Date:** 2026-12-01

## Findings

**F1. A rule "binds no one."** Whether it binds is the Owner's to say. Nothing else waits.
EOF
expectSaying 1 "weekly: an open audit that leaves a finding to the Owner is listed, by its own sentence" "| AUD-0001 | Audit | OPEN | Whether it binds is the Owner's to say. |" weekly
expectSaying 1 "weekly: an open audit with no dated note for 14 days is listed" "| AUD-0001 | Audit | OPEN | 2026-12-01 | 29 |" weekly

printf '\n## 2026-12-28: the Owner'"'"'s word\n\nHe ruled that it binds.\n' >> "$WORK/weekly/RECORDS/AUDITS/AUD-0001_A_LOOK.md"
expectSaying 0 "weekly: an audit's dated heading is a dated note, & starts its last word" "Gone quiet: 0" weekly

sed -i 's/^\*\*Status:\*\* OPEN/**Status:** CLOSED/; /^## 2026-12-28/,$d' "$WORK/weekly/RECORDS/AUDITS/AUD-0001_A_LOOK.md"
expectSaying 0 "weekly: a closed audit is not listed" "Waiting on the Owner: 0" weekly

mkdir -p "$WORK/notrepo"
expectSaying 2 "weekly: a folder that is not this repository exits 2" "Name the root of this repository" $WL "$WORK/notrepo"

# The test cell's suites step, T-PURPLE-010, with no machine: each way a suite can end is planted, & the row it gets is read. NCR-0091.
CELLSUITES="python3 $TOOLS/cell/tests/suites_tests.py"
expectSaying 1 "cell: a suite that prints a failed check & then stops with 4 is a failure" "FAIL  final  test_x" $CELLSUITES fail-then-4
expectSaying 0 "cell: a suite that stops with 4 & fails nothing, as the release's does, is SKIP" "SKIP  final  test_x" $CELLSUITES stopped-4
expectSaying 1 "cell: a suite that stops with 4 where the release's copy passes is a failure" "FAIL  final  test_x" $CELLSUITES lost-part
expectSaying 1 "cell: a suite that prints a failed check & then says the computer is busy is a failure" "FAIL  final  test_x" $CELLSUITES fail-then-75
expectSaying 0 "cell: a suite that finds the computer busy & then passes is a pass, & never FLAKY" "& 1 once the computer was quiet" $CELLSUITES busy-then-pass
expectSaying 0 "cell: a suite that finds the computer busy every time is BUSY, & no failure" "BUSY  final  test_x" $CELLSUITES busy-always
expectSaying 1 "cell: a suite that finds the computer busy & then fails is a failure" "FAIL  final  test_x" $CELLSUITES busy-then-fail
expectSaying 0 "cell: test_starter has a row on a tree it is not for" "SKIP  final  test_starter" $CELLSUITES every-row
expectSaying 0 "cell: test_quarantine has a row on a tree it is not for" "SKIP  final  test_quarantine" $CELLSUITES every-row

# The links a workspace's tar saves as plain files, & relink.py puts back, T-PURPLE-009, with no machine. NCR-0107.
RELINK="python3 $TOOLS/cell/tests/relink_tests.py"
expectSaying 0 "cell: a link the tar saved as a plain file is put back" "root/usr/bin/php is a link to /etc/alternatives/php" $RELINK saved-as-file
expectSaying 0 "cell: a plain file that holds more than the link's target is left as it is" "root/usr/bin/php is a plain file holding" $RELINK changed-since
expectSaying 0 "cell: a plain file in the archive stays one, whatever it holds" "root/etc/motd is a plain file holding" $RELINK a-real-file
expectSaying 0 "cell: a link the tar kept is left as it is" "root/usr/bin/vi is a link to vim.basic" $RELINK already-a-link
expectSaying 0 "cell: a link whose name leaves the folder is refused" "& 1 refused" $RELINK leaves-folder
expectSaying 0 "cell: nothing outside the folder is written for a name that leaves it" "escape is a plain file holding" $RELINK leaves-folder
expectSaying 0 "cell: nothing is written through a folder that is a link out of it" "outside/lock is a plain file holding" $RELINK under-a-link
expectSaying 2 "cell: words that are no archive exit 2" "It had put back 0 links." $RELINK not-an-archive

# How runs.py splits a run into parts & reads them back, T-PURPLE-013, with no machine & no GitHub. NCR-0091.
RUNS="python3 $TOOLS/cell/tests/runs_tests.py"
expectSaying 0 "cell: a long suite's rounds go to several parts, & none is lost" "test_budgets 4+3+3" $RUNS plan
expectSaying 0 "cell: a fault planted in an installation is left, with one whose suite is not there or is left out" "left: test_starter, F09, E10, E36, E100" $RUNS plan
expectSaying 0 "cell: --only plans the suite it names, & no other" "rounds by part: test_gate 5+5" $RUNS plan-only
expectSaying 0 "cell: --only plans the fault it names, & leaves nothing" "faults: F01; left: " $RUNS plan-only
expectSaying 2 "cell: --only naming what the tree does not hold stops with 2" "not in this tree, or not for a part: F77." $RUNS only-unknown
expectSaying 0 "cell: parts that all passed pass the run" "ALL PASSED." $RUNS all-passed
expectSaying 1 "cell: a part never run fails the run" "1 missing (02)" $RUNS part-missing
expectSaying 1 "cell: a round that failed fails the run" "1 of 2 rounds passed, 1 FAIL" $RUNS round-failed
expectSaying 1 "cell: a round not run fails the run" "1 of 2 rounds passed, 1 not run" $RUNS round-not-run
expectSaying 1 "cell: a fault no planter reported fails the run" "NOT REPORTED E36" $RUNS not-reported
expectSaying 1 "cell: a planter that stopped fails the run, whatever it printed" "ENDED     part 02, engine, with 2" $RUNS planter-stopped
expectSaying 1 "cell: a fault missed fails the run" "MISSED    F01" $RUNS fault-missed
expectSaying 2 "cell: a folder that is no product's tree stops with 2" "is no tree of a product" $RUNS no-tree

echo
echo "$PASS passed, $FAIL failed."
[ "$FAIL" = 0 ]
