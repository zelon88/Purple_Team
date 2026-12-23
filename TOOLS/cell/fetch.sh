#!/bin/bash
# Fetches images of the test cell that are built already, checks them & loads them. They are kept in Town_Archive, which is private,
# as a release named test-cell. Its workflow "Test cell" builds them on GitHub's machines, which reach every host a product's documents name.
#
# Usage, as root:
#   fetch.sh                  List what is there.
#   fetch.sh <image> ...      Fetch each & load it, with what it rests on first. For an inspection: <product>-<tag> & <product>-<tag>-tests
#
# It needs gh, signed in to an account that can read Town_Archive. An image that is loaded already is left as it is.
# What cannot be fetched can always be made here instead: inspect.py prepare <Product> <clone> <tag>.
# Exit 0: done. Exit 2: it could not be done, & why is on stderr.

set -u
CELL="$(cd "$(dirname "$0")" && pwd)/cell.sh"
STORE="zelon88/Town_Archive"
RELEASE="test-cell"
stop() { echo "fetch: $*" >&2; exit 2; }
command -v gh > /dev/null || stop "gh is not installed."

# An image larger than a release may hold in one file is kept in parts, which are joined before the whole is checked.
there="$(gh api "repos/$STORE/releases/tags/$RELEASE" --jq '.assets[] | "\(.name)\t\(.size)"' 2> /dev/null)" || stop "$STORE has no release named $RELEASE, or this account cannot read it."
if [ $# = 0 ]; then
  echo "$there" | grep -v '\.sha256' | awk -F'\t' '{ name = $1; sub(/\.tar\.zst.*/, "", name); size[name] += $2 } END { for (name in size) printf "%-34s %6d MB\n", name, size[name] / 1048576 }' | sort
  exit 0
fi

# Fetch one image & what it rests on. Every image but the base itself rests on the base.
get() {
  local image="$1" folder part
  [[ "$image" =~ ^[a-z0-9][a-z0-9._-]*$ ]] || stop "\"$image\" is no name for an image."
  "$CELL" list | grep -qE "^image +$image " && return 0
  echo "$there" | grep -qE "^${image//./\\.}\.tar\.zst\.sha256	" || stop "$RELEASE holds no image named $image. fetch.sh alone lists what it holds."
  case "$image" in base) ;; *-tests) get "${image%-tests}" ;; *) get base ;; esac
  folder="$(mktemp -d /tmp/fetch.XXXXXX)" || exit 2
  gh release download "$RELEASE" -R "$STORE" -D "$folder" -p "$image.tar.zst*" || stop "$image could not be fetched."
  if [ ! -f "$folder/$image.tar.zst" ]; then
    for part in "$folder/$image.tar.zst.part-"*; do cat "$part" >> "$folder/$image.tar.zst" && rm -f -- "$part"; done
  fi
  "$CELL" load "$folder/$image.tar.zst" "$image" || exit 2
  rm -f -- "$folder/$image.tar.zst" "$folder/$image.tar.zst.sha256" && rmdir -- "${folder:?}"
  echo "$image is loaded."
}
for image in "$@"; do get "$image"; done
