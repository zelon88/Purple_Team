#!/usr/bin/env python3
"""Tests of how the test cell puts back the links a workspace's tar saved as plain files, T-PURPLE-009, with no machine.

Usage:
    python3 TOOLS/cell/tests/relink_tests.py CASE

Each CASE makes an image's folder as a workspace's tar would leave it, & an archive of what the folder should hold, & runs
relink.py on them. It prints what relink.py said & what one path holds then, & exits as relink.py did. NCR-0107 is why it is here.

Cases:
    saved-as-file     A link the tar saved as a plain file that holds its target. It is put back.
    changed-since     A plain file that holds more than the link's target. It is left as it is.
    a-real-file       A plain file in the archive, holding words that read like a link's target. It is left as it is.
    already-a-link    A link the tar kept. It is left as it is.
    leaves-folder     A link whose name leads out of the folder, where a file outside holds its target. It is refused, & left.
    under-a-link      A link inside a folder that is a link out of the folder. It is refused, & nothing is written through it.
    not-an-archive    Words that are no archive. Exit 2.
"""
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
RELINK = os.path.join(HERE, '..', 'relink.py')
PHP = [('root', 'folder', ''), ('root/usr', 'folder', ''), ('root/usr/bin', 'folder', '')]

# Each case: the archive's members, by their names in the image's folder; what the work folder holds before, by paths in it, where
# {work} is its own path; & the path to read after. An archive of None is words that are no archive.
CASES = {
    'saved-as-file': ([*PHP, ('root/usr/bin/php', 'link', '/etc/alternatives/php')],
                      [('image/' + name, kind, words) for name, kind, words in PHP] + [('image/root/usr/bin/php', 'file', '/etc/alternatives/php')],
                      'image/root/usr/bin/php'),
    'changed-since': ([*PHP, ('root/usr/bin/php', 'link', '/etc/alternatives/php')],
                      [('image/' + name, kind, words) for name, kind, words in PHP] + [('image/root/usr/bin/php', 'file', '/etc/alternatives/php\n')],
                      'image/root/usr/bin/php'),
    'a-real-file': ([('root', 'folder', ''), ('root/etc', 'folder', ''), ('root/etc/motd', 'file', '/etc/alternatives/php')],
                    [('image/root', 'folder', ''), ('image/root/etc', 'folder', ''), ('image/root/etc/motd', 'file', '/etc/alternatives/php')],
                    'image/root/etc/motd'),
    'already-a-link': ([*PHP, ('root/usr/bin/vi', 'link', 'vim.basic')],
                       [('image/' + name, kind, words) for name, kind, words in PHP] + [('image/root/usr/bin/vi', 'link', 'vim.basic')],
                       'image/root/usr/bin/vi'),
    'leaves-folder': ([('../escape', 'link', '/etc/passwd')],
                      [('image', 'folder', ''), ('escape', 'file', '/etc/passwd')],
                      'escape'),
    'under-a-link': ([('root', 'folder', ''), ('root/var', 'folder', ''), ('root/var/run', 'link', '{work}/outside'), ('root/var/run/lock', 'link', '/run/lock')],
                     [('image/root', 'folder', ''), ('image/root/var', 'folder', ''), ('outside', 'folder', ''),
                      ('image/root/var/run', 'link', '{work}/outside'), ('outside/lock', 'file', '/run/lock')],
                     'outside/lock'),
    'not-an-archive': (None, [('image', 'folder', '')], 'image'),
}


# One member of an archive, owned by whoever runs the test: a folder, a plain file holding its words, or a link to them.
def memberOf(name, kind, words):
    info = tarfile.TarInfo(name)
    info.uid, info.gid, info.mtime = os.getuid(), os.getgid(), 1767225600
    if kind == 'folder':
        info.type, info.mode = tarfile.DIRTYPE, 0o755
        return info, None
    if kind == 'link':
        info.type, info.linkname = tarfile.SYMTYPE, words
        return info, None
    data = words.encode('utf-8')
    info.size, info.mode = len(data), 0o644
    return info, io.BytesIO(data)


# An archive of the members, as bytes, as cell.sh packs one: PAX, & each name under the image's folder.
def archiveOf(members, work):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode='w', format=tarfile.PAX_FORMAT) as archive:
        for name, kind, words in members:
            archive.addfile(*memberOf(name if name.startswith('..') else './' + name, kind, words.replace('{work}', work)))
    return buffer.getvalue()


# Makes the work folder hold what the case says it holds before relink.py runs.
def plant(work, held):
    for path, kind, words in held:
        where = os.path.join(work, path)
        if kind == 'folder':
            os.makedirs(where, exist_ok=True)
        elif kind == 'link':
            os.symlink(words.replace('{work}', work), where)
        else:
            with open(where, 'w', encoding='utf-8') as handle:
                handle.write(words)


# What a path holds: a link & its target, a plain file & its words, a folder, or nothing.
def holds(path):
    if os.path.islink(path):
        return 'a link to ' + os.readlink(path)
    if os.path.isfile(path):
        with open(path, encoding='utf-8') as handle:
            return 'a plain file holding "' + handle.read() + '"'
    return 'a folder' if os.path.isdir(path) else 'nothing'


# Runs one case & returns relink.py's exit status.
def main(arguments):
    if len(arguments) != 1 or arguments[0] not in CASES:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    members, held, read = CASES[arguments[0]]
    work = tempfile.mkdtemp(prefix='relink-')
    try:
        plant(work, held)
        words = b'These words are no archive.\n' * 40 if members is None else archiveOf(members, work)
        ran = subprocess.run([sys.executable, '-I', RELINK, os.path.join(work, 'image')], input=words, capture_output=True)
        print((ran.stdout + ran.stderr).decode('utf-8', 'replace'), end='')
        print(f'then: {read.removeprefix("image/")} is {holds(os.path.join(work, read))}')
        return ran.returncode
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
