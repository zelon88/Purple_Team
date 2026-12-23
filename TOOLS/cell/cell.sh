#!/bin/bash
# The test cell: one clean machine for every inspection, built once & thrown away after each use.
#
# An image is a folder that holds a whole system, & is never written to. A machine is an image with an empty layer over it:
# what is installed, changed or broken in it lands in that layer, & a reset throws the layer away, which takes no time.
# What a machine holds can be kept as a new image, so a release that takes an hour to install is installed once.
#
# Usage, as root:
#   cell.sh build                          Make the clean machine, image "base", from Ubuntu's own archive.
#   cell.sh new <machine> <image>          Make a machine from an image.
#   cell.sh in <machine> <command...>      Run a command in it, as root, from /root. --offline before the command gives it no network,
#                                          & a web server of its own, so that several machines can run at once.
#   cell.sh put <machine> <file|folder> <path>    Copy something in. It is root's there, whoever holds it here.
#   cell.sh keep <machine> <image>         Keep the machine as a new image. The machine goes on from it.
#   cell.sh reset <machine>                Throw away what was done in it.
#   cell.sh drop <machine> | rmi <image>   Remove a machine, or an image nothing rests on.
#   cell.sh list                           What there is, & how large.
#   cell.sh pack <image> <file>            Write an image to one file, with its SHA-256 beside it. What it rests on is an image of its own.
#   cell.sh load <file> <image>            Read one back, after its SHA-256 is checked. What it rests on is loaded first.
#
# CELL_HOME names the folder everything is kept in, /var/cell unless it is set.
#
# It needs root, a kernel with overlayfs, & mmdebstrap to build, zstd & tar to pack. It changes nothing outside CELL_HOME.
# What runs in a machine is contained by namespaces & a root of its own, & shares this kernel. It is a test bench & no boundary:
# run nothing in it that you would not run on this computer.
#
# Exit 0: done. For "in", the command's own exit status. Exit 2: it could not be done, & why is on stderr.

set -u
CELL_HOME="${CELL_HOME:-/var/cell}"
IMAGES="${CELL_HOME:?}/images"
MACHINES="${CELL_HOME:?}/machines"
RELEASE="noble"
MIRROR="http://archive.ubuntu.com/ubuntu"
SECURITY="http://security.ubuntu.com/ubuntu"

# Say why it cannot go on, & stop.
stop() {
  echo "cell: $*" >&2
  exit 2
}

# Refuse a name that could leave its folder.
checkName() {
  [[ "${1:-}" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || stop "\"${1:-}\" is no name for a machine or an image. Use letters, digits, dots & dashes."
}

# Print an image's folders, newest layer first, joined as overlayfs reads them.
layersOf() {
  local image="$1" chain="" folder
  while [ -n "$image" ]; do
    folder="$IMAGES/$image"
    [ -d "$folder/root" ] || stop "There is no image named $image."
    chain="${chain:+$chain:}$folder/root"
    image="$(cat "$folder/parent" 2>/dev/null)"
  done
  echo "$chain"
}

# Mount a machine's root, if it is not mounted yet.
mountMachine() {
  local folder="$MACHINES/$1" layers
  [ -d "$folder" ] || stop "There is no machine named $1."
  mountpoint -q "$folder/root" && return 0
  layers="$(layersOf "$(cat "$folder/image")")" || exit 2
  # redirect_dir lets a folder from the image be renamed, as -u renames the installation it replaces. Without it the kernel refuses.
  mount -t overlay overlay -o "redirect_dir=on,lowerdir=$layers,upperdir=$folder/upper,workdir=$folder/work" "$folder/root" ||
    stop "The machine $1 could not be mounted. Does this kernel have overlayfs?"
}

# Take a machine's root away. Nothing in it is lost.
unmountMachine() {
  local folder="$MACHINES/$1"
  mountpoint -q "$folder/root" || return 0
  umount "$folder/root" || stop "The machine $1 is in use."
}

# Make the clean machine. It is what a server install leaves, & nothing of ours goes in.
buildBase() {
  local folder="$IMAGES/base" began
  [ -e "$folder" ] && stop "The image base is there already. Remove it first: cell.sh rmi base"
  command -v mmdebstrap > /dev/null || stop "mmdebstrap is not installed: apt-get install mmdebstrap"
  began="$(date +%s)"
  mkdir -p "$folder"
  mmdebstrap --quiet --variant=important --components=main,universe,restricted,multiverse \
    --include=ca-certificates,curl,dbus,file,git,iproute2,less,locales,openssl,procps,python3,sudo,systemd,systemd-sysv \
    --setup-hook='mkdir -p "$1/usr/sbin"; printf "#!/bin/sh\nexit 101\n" > "$1/usr/sbin/policy-rc.d"; chmod 755 "$1/usr/sbin/policy-rc.d"' \
    "$RELEASE" "$folder/root" \
    "deb $MIRROR $RELEASE main universe restricted multiverse" \
    "deb $MIRROR $RELEASE-updates main universe restricted multiverse" \
    "deb $SECURITY $RELEASE-security main universe restricted multiverse" || { rm -rf "${IMAGES:?}/base"; stop "The clean machine could not be built."; }
  chroot "$folder/root" dpkg-query -W -f '${Package} ${Version}\n' > "$folder/packages"
  date -u +%Y-%m-%dT%H:%M:%SZ > "$folder/made"
  echo "base: $(wc -l < "$folder/packages") packages, $(du -sm "$folder/root" | cut -f1) MB, in $(( $(date +%s) - began )) seconds."
}

# Run a command in a machine. The new root is reached by pivot_root & not by chroot, because the kernel lets nobody make a user
# namespace from inside a chroot, & bubblewrap makes one. /proc is mounted whole for the same reason.
runIn() {
  local offline="" name root
  name="$1"; shift
  [ "${1:-}" = "--offline" ] && { offline="--net"; shift; }
  [ $# -gt 0 ] || stop "Say what to run in $name."
  mountMachine "$name"
  root="$MACHINES/$name/root"
  CELL_ROOT="$root" CELL_NAME="$name" CELL_OFFLINE="$offline" unshare --mount --pid --ipc --uts $offline --fork --kill-child bash -c '
    set -e
    mount --make-rprivate /
    mount --rbind "$CELL_ROOT" "$CELL_ROOT"
    cd "$CELL_ROOT"
    mkdir -p proc sys dev run tmp
    mount -t proc proc proc
    mount -t sysfs -o ro sysfs sys 2>/dev/null || mount --rbind /sys sys
    mount -t tmpfs -o mode=755 tmpfs dev
    mkdir -p dev/pts dev/shm dev/net
    for node in null zero full random urandom tty fuse net/tun; do
      [ -e "/dev/$node" ] && touch "dev/$node" && mount --bind "/dev/$node" "dev/$node"
    done
    mount -t devpts -o newinstance,ptmxmode=0666,mode=620 devpts dev/pts
    ln -s pts/ptmx dev/ptmx
    ln -s /proc/self/fd dev/fd; ln -s /proc/self/fd/0 dev/stdin; ln -s /proc/self/fd/1 dev/stdout; ln -s /proc/self/fd/2 dev/stderr
    mount -t tmpfs -o mode=1777 tmpfs dev/shm
    mount -t tmpfs -o mode=755 tmpfs run
    mkdir -p run/lock; chmod 1777 run/lock
    # The way out is lent for as long as the command runs: who answers for a name, & a proxy with its certificate where this computer has
    # one. Both are laid in /run, which is memory, so neither lands in an image.
    ways=()
    if [ -n "$CELL_OFFLINE" ]; then ways+=(CELL_OFFLINE=1); else
      mkdir -p run/systemd/resolve; cp -L /etc/resolv.conf run/systemd/resolve/stub-resolv.conf
      for name in https_proxy HTTPS_PROXY no_proxy NO_PROXY; do [ -z "${!name:-}" ] || ways+=("$name=${!name}"); done
      if [ -r "${SSL_CERT_FILE:-}" ]; then
        cp "$SSL_CERT_FILE" run/cell-ca.crt; chmod 644 run/cell-ca.crt
        for name in SSL_CERT_FILE CURL_CA_BUNDLE GIT_SSL_CAINFO PIP_CERT REQUESTS_CA_BUNDLE NODE_EXTRA_CA_CERTS; do ways+=("$name=/run/cell-ca.crt"); done
      fi
    fi
    hostname "$CELL_NAME"
    pivot_root . .
    umount -l .
    [ -z "$CELL_OFFLINE" ] || ip link set lo up
    cd /root
    exec env -i HOME=/root LANG=C.UTF-8 PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin TERM="${TERM:-dumb}" "${ways[@]}" "$@"
  ' cell "$@"
}

# Everything is read before anything is run, so changing this file never changes a command that is still running.
main() {
[ "$(id -u)" = 0 ] || stop "Run it as root."
mkdir -p "$IMAGES" "$MACHINES"
local action="${1:-}" folder layers parent result; [ $# -gt 0 ] && shift
case "$action" in
  build)
    buildBase
    ;;
  new)
    [ $# = 2 ] || stop "Usage: cell.sh new <machine> <image>"
    checkName "$1"; checkName "$2"
    [ -e "$MACHINES/$1" ] && stop "The machine $1 is there already."
    layersOf "$2" > /dev/null || exit 2
    mkdir -p "$MACHINES/$1/upper" "$MACHINES/$1/work" "$MACHINES/$1/root"
    echo "$2" > "$MACHINES/$1/image"
    mountMachine "$1"
    ;;
  in)
    [ $# -ge 2 ] || stop "Usage: cell.sh in <machine> [--offline] <command...>"
    checkName "$1"
    runIn "$@"
    ;;
  put)
    [ $# = 3 ] || stop "Usage: cell.sh put <machine> <file|folder> <path>"
    checkName "$1"; mountMachine "$1"
    mkdir -p "$MACHINES/$1/root$(dirname "/$3")"
    cp -a "$2" "$MACHINES/$1/root/$3" && chown -hR 0:0 "$MACHINES/$1/root/$3"
    ;;
  keep)
    [ $# = 2 ] || stop "Usage: cell.sh keep <machine> <image>"
    checkName "$1"; checkName "$2"
    [ -d "$MACHINES/$1" ] || stop "There is no machine named $1."
    [ -e "$IMAGES/$2" ] && stop "The image $2 is there already."
    unmountMachine "$1"
    mkdir -p "$IMAGES/$2"
    mv "$MACHINES/$1/upper" "$IMAGES/$2/root"
    mv "$MACHINES/$1/image" "$IMAGES/$2/parent"
    date -u +%Y-%m-%dT%H:%M:%SZ > "$IMAGES/$2/made"
    rm -rf "${MACHINES:?}/${1:?}/work"
    mkdir -p "$MACHINES/$1/upper" "$MACHINES/$1/work"
    echo "$2" > "$MACHINES/$1/image"
    mountMachine "$1"
    ;;
  reset)
    [ $# = 1 ] || stop "Usage: cell.sh reset <machine>"
    checkName "$1"; [ -d "$MACHINES/$1" ] || stop "There is no machine named $1."
    unmountMachine "$1"
    rm -rf "${MACHINES:?}/${1:?}/upper" "${MACHINES:?}/${1:?}/work"
    mkdir -p "$MACHINES/$1/upper" "$MACHINES/$1/work"
    mountMachine "$1"
    ;;
  drop)
    [ $# = 1 ] || stop "Usage: cell.sh drop <machine>"
    checkName "$1"; [ -d "$MACHINES/$1" ] || stop "There is no machine named $1."
    unmountMachine "$1"
    rm -rf "${MACHINES:?}/${1:?}"
    ;;
  rmi)
    [ $# = 1 ] || stop "Usage: cell.sh rmi <image>"
    checkName "$1"; [ -d "$IMAGES/$1" ] || stop "There is no image named $1."
    grep -lxF "$1" "$MACHINES"/*/image "$IMAGES"/*/parent 2>/dev/null | grep -q . && stop "Something still rests on the image $1."
    rm -rf "${IMAGES:?}/${1:?}"
    ;;
  list)
    for folder in "$IMAGES"/*/; do [ -d "$folder" ] && printf 'image    %-34s %6s MB  %s%s\n' "$(basename "$folder")" "$(du -sm "$folder/root" | cut -f1)" "$(cat "$folder/made" 2>/dev/null)" "$([ -f "$folder/parent" ] && echo "  over $(cat "$folder/parent")")"; done
    for folder in "$MACHINES"/*/; do [ -d "$folder" ] && printf 'machine  %-34s %6s MB  from %s\n' "$(basename "$folder")" "$(du -sm "$folder/upper" | cut -f1)" "$(cat "$folder/image")"; done
    true
    ;;
  pack)
    [ $# = 2 ] || stop "Usage: cell.sh pack <image> <file>"
    checkName "$1"; [ -d "$IMAGES/$1/root" ] || stop "There is no image named $1."
    # As root, & with every attribute, because overlayfs keeps what a layer removes or renames in attributes & in device files.
    tar --numeric-owner --acls --xattrs --xattrs-include='*' -C "$IMAGES/$1" -cf - . | zstd -q -T0 -10 -f -o "$2"; result=("${PIPESTATUS[@]}")
    [ "${result[0]}" = 0 ] && [ "${result[1]}" = 0 ] || stop "The image $1 could not be packed."
    ( cd "$(dirname "$2")" && sha256sum "$(basename "$2")" > "$(basename "$2").sha256" )
    cat "$2.sha256"
    ;;
  load)
    [ $# = 2 ] || stop "Usage: cell.sh load <file> <image>"
    checkName "$2"; [ -e "$IMAGES/$2" ] && stop "The image $2 is there already."
    [ -f "$1.sha256" ] || stop "$1 has no SHA-256 beside it."
    ( cd "$(dirname "$1")" && sha256sum --quiet -c "$(basename "$1").sha256" ) || stop "$1 is not the file its SHA-256 names."
    mkdir -p "$IMAGES/$2"
    zstd -q -dc "$1" | tar --numeric-owner --acls --xattrs --xattrs-include='*' -C "$IMAGES/$2" -xf -; result=("${PIPESTATUS[@]}")
    parent="$(cat "$IMAGES/$2/parent" 2>/dev/null)"
    if [ "${result[0]}" != 0 ] || [ "${result[1]}" != 0 ] || { [ -n "$parent" ] && [ ! -d "$IMAGES/$parent/root" ]; }; then
      rm -rf "${IMAGES:?}/${2:?}"
      [ -z "$parent" ] || [ -d "$IMAGES/$parent/root" ] || stop "$1 rests on the image $parent, which is not here. Load that one first."
      stop "$1 could not be read."
    fi
    ;;
  *)
    sed -n '2,32p' "$0" | sed 's/^# \{0,1\}//'
    [ -z "$action" ] || exit 2
    ;;
esac
}
main "$@"; exit $?
