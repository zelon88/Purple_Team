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

G="python3 $TOOLS/release_gate.py"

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

makeGate; sed -i '0,/^- \[x\]/s//- [ ]/' "$WORK/body.md"
expect 1 "gate: an unticked box fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeGate; cp "$TOOLS/templates/release_pull_request.md" "$WORK/body.md"; sed -i 's/^- \[ \]/- [x]/' "$WORK/body.md"
expect 1 "gate: template text as acceptance fails" $G Prod 1.2.3 --pr-body "$WORK/body.md" --purple-team "$WORK/pt"

makeGate
expect 2 "gate: a bad version exits 2" $G Prod banana --purple-team "$WORK/pt"

echo
echo "$PASS passed, $FAIL failed."
[ "$FAIL" = 0 ]
