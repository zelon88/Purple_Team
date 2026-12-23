#!/bin/bash
# Tests of the test cell itself, T-PURPLE-009. Run it as root once "cell.sh build" has made the image base: it takes about a minute.
# It makes machines & images whose names begin with celltest, & takes them away again. Exit 0 where every one behaves as expected.
set -u
CELL="$(cd "$(dirname "$0")/.." && pwd)/cell.sh"
PASS=0; FAIL=0; SAID="$(mktemp)"; PACKED="$(mktemp -u /tmp/celltest.XXXXXX.tar.zst)"
expect() {
  local want="$1" name="$2" words="$3"; shift 3
  "$@" > "$SAID" 2>&1; local got=$?
  if [ "$got" = "$want" ] && { [ -z "$words" ] || grep -q -F -- "$words" "$SAID"; }; then echo "PASS  $name"; PASS=$((PASS + 1))
  else echo "FAIL  $name (wanted $want saying \"$words\", got $got)"; sed 's/^/      /' "$SAID"; FAIL=$((FAIL + 1)); fi
}
expect 2 "a name that leaves its folder is refused" "is no name" "$CELL" new ../celltest base
expect 2 "an image there is none of is refused" "no image named" "$CELL" new celltest celltest-none
expect 0 "a machine is made" "" "$CELL" new celltest base
expect 2 "a second one of its name is refused" "there already" "$CELL" new celltest base
expect 7 "a command's own exit status comes back" "" "$CELL" in celltest sh -c 'exit 7'
expect 0 "it is root of its own system" "uid=0" "$CELL" in celltest id
expect 0 "something is written in it" "" "$CELL" in celltest sh -c 'echo kept > /root/written; mv /usr/share/doc /usr/share/doc-moved'
expect 0 "a folder that came from the image was renamed" "" "$CELL" in celltest test -d /usr/share/doc-moved
expect 0 "it is kept as an image" "" "$CELL" keep celltest celltest-image
expect 0 "the machine goes on from it" "kept" "$CELL" in celltest cat /root/written
expect 2 "an image something rests on is not removed" "Something still rests" "$CELL" rmi celltest-image
expect 0 "something else is written" "" "$CELL" in celltest sh -c 'echo gone > /root/later'
expect 0 "a reset is done" "" "$CELL" reset celltest
expect 1 "& what was written since is gone" "" "$CELL" in celltest test -e /root/later
expect 0 "but what the image holds is not" "kept" "$CELL" in celltest cat /root/written
expect 0 "the base never saw any of it" "" "$CELL" new celltest-clean base
expect 1 "not the file" "" "$CELL" in celltest-clean test -e /root/written
expect 0 "nor the folder's new name" "" "$CELL" in celltest-clean test -d /usr/share/doc
expect 0 "--offline leaves only itself" "lo" "$CELL" in celltest --offline ip -br addr
expect 1 "& reaches nothing" "" "$CELL" in celltest --offline sh -c 'getent hosts github.com || exit 1'
expect 0 "a namespace can be built inside, as a sandbox needs" "0" "$CELL" in celltest unshare --user --map-root-user id -u
expect 0 "an image is packed" "celltest" "$CELL" pack celltest-image "$PACKED"
expect 0 "& read back" "" "$CELL" load "$PACKED" celltest-loaded
expect 0 "a machine is made from what was read back" "" "$CELL" new celltest-again celltest-loaded
expect 0 "& holds what was kept" "kept" "$CELL" in celltest-again cat /root/written
expect 0 "with the folder under its new name" "" "$CELL" in celltest-again test -d /usr/share/doc-moved
expect 1 "& not under its old one" "" "$CELL" in celltest-again test -e /usr/share/doc
printf 'x' >> "$PACKED"
expect 2 "a file that is not the one its SHA-256 names is refused" "is not the file" "$CELL" load "$PACKED" celltest-other
expect 2 "a command it does not know is refused" "Usage" "$CELL" frob
for machine in celltest celltest-clean celltest-again; do "$CELL" drop "$machine" > /dev/null 2>&1; done
expect 0 "an image nothing rests on is removed" "" "$CELL" rmi celltest-image
expect 0 "& so is the other" "" "$CELL" rmi celltest-loaded
rm -f -- "$SAID" "$PACKED" "$PACKED.sha256"
echo; echo "$PASS passed, $FAIL failed."
[ "$FAIL" = 0 ]
