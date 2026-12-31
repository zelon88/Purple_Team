#!/bin/bash
# Fetches images of the test cell that are built already, checks them & loads them. They are kept in Town_Archive, which is private,
# as a release named test-cell. Its workflow "Test cell" builds them on GitHub's machines, which reach every host a product's documents name.
#
# Usage, as root:
#   fetch.sh                  List what is there.
#   fetch.sh <image> ...      Fetch each & load it, with what it rests on first. For an inspection: <product>-<tag> & <product>-<tag>-tests
#
# It needs gh, signed in to an account that can read Town_Archive, zstd & Python 3. An image that is here already is used as it is only
# where it is the one the store holds now, by its SHA-256. One made here, or one the store has built again since, is refused, because an
# image built on the store's would not rest on it. Fetch into another place with CELL_HOME=<folder>, or take it away with cell.sh rmi.
# Where this workspace's tar saves an image's links as plain files, relink.py puts them back. NCR-0107 says why that is allowed.
# What cannot be fetched can always be made here instead: inspect.py prepare <Product> <clone> <tag>.
# Exit 0: done. Exit 2: it could not be done, & why is on stderr.

set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
CELL="$HERE/cell.sh"
IMAGES="${CELL_HOME:-/var/cell}/images"
STORE="zelon88/Town_Archive"
RELEASE="test-cell"

# Say why it cannot go on, & stop.
stop() { echo "fetch: $*" >&2; exit 2; }

# Fetch one file of the store into a folder, by GitHub's REST API. gh release download asks GraphQL first, which our sessions are refused.
fetchFile() {
  local id; id="$(echo "$THERE" | awk -F'\t' -v name="$1" '$1 == name { print $3 }')"
  [ -n "$id" ] && gh api -H 'Accept: application/octet-stream' "repos/$STORE/releases/assets/$id" > "$2/$1" || stop "$1 could not be fetched."
}

# Fetch one image & what it rests on, & load it. Every image but the base itself rests on the base.
get() {
  local image="$1" folder name part sum
  [[ "$image" =~ ^[a-z0-9][a-z0-9._-]*$ ]] || stop "\"$image\" is no name for an image."
  echo "$THERE" | grep -qE "^${image//./\\.}\.tar\.zst\.sha256	" || stop "$RELEASE holds no image named $image. fetch.sh alone lists what it holds."
  folder="$SCRATCH/$image"
  mkdir -p "$folder" && fetchFile "$image.tar.zst.sha256" "$folder"
  sum="$(cut -d ' ' -f 1 "$folder/$image.tar.zst.sha256")"
  if [ -e "$IMAGES/$image" ]; then
    [ "$(cat "$IMAGES/$image/fetched" 2> /dev/null)" = "$sum" ] && return 0
    stop "The image $image here is not the one $RELEASE holds now, so an image built on the store's would not rest on it. Fetch into another place with CELL_HOME=<folder>, or take it & what rests on it away with cell.sh rmi."
  fi
  case "$image" in base) ;; *-tests) get "${image%-tests}" ;; *) get base ;; esac
  # An image larger than a release may hold in one file is kept in parts, which are joined before the whole is checked.
  for name in $(echo "$THERE" | cut -f 1 | grep -E "^${image//./\\.}\.tar\.zst(\.part-[a-z]+)?$"); do fetchFile "$name" "$folder"; done
  if [ ! -f "$folder/$image.tar.zst" ]; then
    for part in "$folder/$image.tar.zst.part-"*; do cat "$part" >> "$folder/$image.tar.zst" && rm -f -- "$part"; done
  fi
  "$CELL" load "$folder/$image.tar.zst" "$image" || exit 2
  if ! ( set -o pipefail; zstd -q -dc "$folder/$image.tar.zst" | python3 -I "$HERE/relink.py" "$IMAGES/$image" ); then
    "$CELL" rmi "$image"
    stop "The links of $image could not be put back, so it was taken away again."
  fi
  echo "$sum" > "$IMAGES/$image/fetched"
  rm -rf -- "${folder:?}"
  echo "$image is loaded."
}

command -v gh > /dev/null || stop "gh is not installed."
THERE="$(gh api "repos/$STORE/releases/tags/$RELEASE" --jq '.assets[] | "\(.name)\t\(.size)\t\(.id)"' 2> /dev/null)" || stop "$STORE has no release named $RELEASE, or this account cannot read it."
if [ $# = 0 ]; then
  echo "$THERE" | grep -v '\.sha256' | awk -F'\t' '{ name = $1; sub(/\.tar\.zst.*/, "", name); size[name] += $2 } END { for (name in size) printf "%-34s %6d MB\n", name, size[name] / 1048576 }' | sort
  exit 0
fi
SCRATCH="$(mktemp -d "${TMPDIR:-/var/tmp}/fetch.XXXXXXXX")" || exit 2
trap 'rm -rf -- "${SCRATCH:?}"' EXIT
for image in "$@"; do get "$image"; done
