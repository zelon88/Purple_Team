#!/usr/bin/env python3
"""Puts back the links of a test cell image that a workspace's tar saved as plain files, T-PURPLE-009.

A claude.ai workspace's tar does not unpack a link that may lead outside the folder it unpacks into. It saves the link as a plain
file that holds its target, & says to ask the person you work for if the archive is yours & you need the links. An image is a
whole Ubuntu machine, which holds hundreds of such links, /usr/bin/php among them, so without them the machine does not run. The
Owner confirmed at 4:45 PM EST on 2026-12-31 that the test cell's images are ours, & that the Quality Manager & the Tester keep
their links, NCR-0107. fetch.sh, which loads only the test cell's own images, each checked against its SHA-256, runs this after
each. On GitHub's machines tar keeps every link, & this puts back none.

Usage:
    zstd -dc <image>.tar.zst | python3 -I relink.py <the image's folder>

It reads the archive as it streams. A link is put back only where the archive holds a link, & the folder holds a plain file of
that name whose whole content is the link's target, under folders that are folders & not links. Anything else is left as it is,
& a link whose name could leave the folder is refused. Exit 0: done, & it says how many it put back. Exit 2: it could not be done.
"""
import os
import sys
import tarfile


# Where a name in the archive lies in the folder, or None where it could leave it, by its own words or through a folder that is a link.
def inside(folder, name):
    parts = [part for part in name.split('/') if part not in ('', '.')]
    if name.startswith('/') or not parts or '..' in parts:
        return None
    path = folder
    for part in parts[:-1]:
        path = os.path.join(path, part)
        if os.path.islink(path) or not os.path.isdir(path):
            return None
    return os.path.join(path, parts[-1])


# Whether a path is a plain file that holds exactly a link's target, as the workspace's tar leaves a link it would not make.
def savedAsFile(path, target):
    if os.path.islink(path) or not os.path.isfile(path) or os.path.getsize(path) != len(target):
        return False
    with open(path, 'rb') as handle:
        return handle.read() == target


# Reads the archive from stdin & puts back each link the folder holds as a plain file. Returns the exit status.
def main(arguments):
    if len(arguments) != 1 or not os.path.isdir(arguments[0]):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    folder = arguments[0]
    links = back = refused = 0
    try:
        with tarfile.open(fileobj=sys.stdin.buffer, mode='r|') as archive:
            for member in archive:
                if not member.issym():
                    continue
                links += 1
                path = inside(folder, member.name)
                if path is None:
                    refused += 1
                elif savedAsFile(path, os.fsencode(member.linkname)):
                    os.unlink(path)
                    os.symlink(member.linkname, path)
                    os.lchown(path, member.uid, member.gid)
                    os.utime(path, (member.mtime, member.mtime), follow_symlinks=False)
                    back += 1
    except (tarfile.TarError, OSError) as error:
        print(f'relink: {error}. It had put back {back} links.', file=sys.stderr)
        return 2
    print(f"relink: {back} of the archive's {links} links put back"
          + (f', & {refused} refused, whose names could leave the folder' if refused else '') + '.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
