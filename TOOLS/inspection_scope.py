#!/usr/bin/env python3
"""Reads what changed between two versions of a product, & says what an inspection of it looks at. WI-003.

An Inspector looks at what a version changes, & at nothing else. This says what that is, so nobody has to decide it half way through.

Usage:
    python3 TOOLS/inspection_scope.py <repository> <from> <to>             A first inspection: from the newest tag to the final.
    python3 TOOLS/inspection_scope.py <repository> <held> <corrected> --held    A re-inspection: from the held final to the corrected one.
    --quiet     Print the decision alone, & not the lists of files.

<repository> is a git clone that holds both commits. <from>, <to> & the rest are anything git takes for a commit.

It sorts each changed file into one of six kinds, & what an inspection does follows from the kinds it finds:
    words       A document, or a PHP file where only comments changed.
    an approval A DEPENDENCY_APPROVALS.txt, which approval_check.py holds to this repository's register.
    a tool      A test, a checker or a fixture beneath Documentation/Build.
    set up      What installs, updates, configures or pins: the Setup Core, config.php, a manifest, a build script.
    a page      What a browser is sent.
    code        Everything else the product runs.
A file it cannot sort is code. A PHP file whose comments it cannot take out, because this computer has no PHP, is code too.

It decides what is looked at. It judges nothing. Exit 0: said. Exit 2: it could not read the two commits.
"""
import re
import shutil
import signal
import subprocess
import sys

SETUP = re.compile(r'(^|/)(setupCore\.php|config\.php|config-template\.php|[a-z]+-engine-config\.php|depends\.php|Dockerfile'
                   r'|entrypoint\.sh|php\.ini|policy\.xml|debian\.sources|build-[^/]+\.sh|[a-z0-9]+-build\d?\.sh|[a-z0-9]+-python-build\.sh'
                   r'|[a-z0-9]+-setup\.sh|generateBootloaders[^/]*\.sh)$|^\.github/workflows/|^Documentation/Build/patches/')
TOOL = re.compile(r'^Documentation/Build/|^Example/[^/]+/Documentation/Build/')
PAGE = re.compile(r'(^|/)UI/|(^|/)pageCore\.php$|\.(css|js|html?)$')
WORDS = re.compile(r'\.(md|txt|xlsx|png|jpe?g|gif|svg|ico|pdf)$|(^|/)LICENSE$|(^|/)\.gitignore$')
# What a browser would show to be wrong, though it is no page: who is signed in, & how a request is read.
BROWSER = re.compile(r'(^|/)(authentication|page|request|session|identity)[A-Za-z]*\.php$')
APPROVAL = re.compile(r'(^|/)DEPENDENCY_APPROVALS\.txt$')
# A list of planted faults is read by a tool, whatever it is called.
FAULTS = re.compile(r'faults[^/]*\.txt$')
STAMP_LINE = re.compile(r'^\W*(v\d+\.\d+\.\d+[a-z]*)\.?\s*$')
STAMP_ANY = re.compile(r'\b(v\d+\.\d+\.\d+[a-z]*)\b')
KINDS = ('words', 'an approval', 'a tool', 'set up', 'a page', 'code')


def git(repository, *arguments, binary=False):
    result = subprocess.run(['git', '-C', repository, *arguments], capture_output=True)
    if result.returncode != 0:
        raise LookupError(result.stderr.decode('utf-8', 'replace').strip().splitlines()[0] if result.stderr else 'git failed')
    return result.stdout if binary else result.stdout.decode('utf-8', 'replace')


def read(repository, commit, path):
    """A file's bytes at a commit, or None where it has none."""
    try:
        return git(repository, 'show', f'{commit}:{path}', binary=True)
    except LookupError:
        return None


def without_comments(source):
    """PHP source without its comments & spaces, or None where this computer cannot take them out."""
    if source is None or shutil.which('php') is None:
        return None
    result = subprocess.run(['php', '-n', '-w', '/dev/stdin'], input=source, capture_output=True)
    return result.stdout if result.returncode == 0 else None


def kind_of(path, before, after):
    if SETUP.search(path):
        kind = 'set up'
    elif APPROVAL.search(path):
        return 'an approval'
    elif TOOL.search(path) or FAULTS.search(path):
        kind = 'a tool'
    elif WORDS.search(path):
        return 'words'
    elif PAGE.search(path):
        kind = 'a page'
    else:
        kind = 'code'
    if path.endswith('.php') and before is not None and after is not None:
        old, new = without_comments(before), without_comments(after)
        if old is not None and old == new:
            return 'words'
    return kind


def stamp_of(source):
    """The version a file's header gives it, or an empty string."""
    if source is None:
        return ''
    head = source.decode('utf-8', 'replace').splitlines()[:40]
    for line in head:
        match = STAMP_LINE.match(line)
        if match:
            return match.group(1)
    for line in head[:6]:
        match = STAMP_ANY.search(line)
        if match:
            return match.group(1)
    return ''


def said_in(path, text):
    """Whether the changelog's new lines name a file: by its name, or by what its name says, as setupCore.php is the Setup Core."""
    name = path.rsplit('/', 1)[-1]
    stem = name.split('.', 1)[0]
    words = re.sub(r'[-_]', ' ', re.sub(r'(?<=[a-z0-9])(?=[A-Z])', ' ', stem)).lower()
    folder = path.rsplit('/', 2)[-2].lower() if path.count('/') else ''
    text = text.lower()
    return name.lower() in text or stem.lower() in text or words in text or (stem == 'pipeline' and folder and folder in text)


def survey(repository, first, last):
    changed = []
    fields = git(repository, 'diff', '--name-status', '--no-renames', '-z', first, last).split('\0')
    counts = {}
    for line in git(repository, 'diff', '--numstat', '--no-renames', '-z', first, last).split('\0'):
        if line:
            added, removed, path = line.split('\t', 2)
            counts[path] = 0 if added == '-' else int(added) + int(removed)
    for state, path in zip(fields[0::2], fields[1::2]):
        before = None if state == 'A' else read(repository, first, path)
        after = None if state == 'D' else read(repository, last, path)
        changed.append({'state': state, 'path': path, 'kind': kind_of(path, before, after), 'lines': counts.get(path, 0),
                        'before': stamp_of(before), 'after': stamp_of(after)})
    return changed


def grouped(rows):
    """The rows by path, but that fifty language packs or approval records say one thing, so files of one name in many folders are one."""
    groups = {}
    for entry in rows:
        name = entry['path'].rsplit('/', 1)[-1]
        groups.setdefault(name if sum(1 for other in rows if other['path'].endswith('/' + name)) > 4 else entry['path'], []).append(entry)
    return groups


def say_files(changed, kind):
    rows = sorted((entry for entry in changed if entry['kind'] == kind), key=lambda entry: -entry['lines'])
    if not rows:
        return
    print(f'\n{kind.capitalize()}: {len(rows)} file(s), {sum(entry["lines"] for entry in rows)} changed line(s)')
    for name, entries in grouped(rows).items():
        lines = sum(entry['lines'] for entry in entries)
        if len(entries) > 1:
            print(f'  {lines:6}  {name}, in {len(entries)} folders')
            continue
        entry = entries[0]
        stamps = {'A': f'new, {entry["after"] or "no stamp"}', 'D': 'removed'}.get(entry['state'])
        if stamps is None:
            stamps = f'{entry["before"]} -> {entry["after"]}' if entry['before'] != entry['after'] else (f'{entry["after"]}, not moved' if entry['after'] else '')
        print(f'  {lines:6}  {name}  {stamps}'.rstrip())


def main(arguments):
    held, quiet = '--held' in arguments, '--quiet' in arguments
    names = [argument for argument in arguments if not argument.startswith('--')]
    unknown = [argument for argument in arguments if argument.startswith('--') and argument not in ('--held', '--quiet')]
    if len(names) != 3 or unknown:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    repository, first, last = names
    try:
        begins, ends = (git(repository, 'rev-parse', '--verify', f'{name}^{{commit}}').strip() for name in (first, last))
        tree = git(repository, 'rev-parse', f'{ends}^{{tree}}').strip()
        changed = survey(repository, begins, ends)
        changelog = '\n'.join(line[1:] for line in git(repository, 'diff', '-U0', begins, ends, '--', '*CHANGELOG.txt').splitlines()
                              if line.startswith('+') and not line.startswith('+++'))
    except (LookupError, OSError) as reason:
        print(f'inspection_scope: {reason}', file=sys.stderr)
        return 2
    kinds = {kind: [entry for entry in changed if entry['kind'] == kind] for kind in KINDS}
    print(f'{first} ({begins[:7]}) -> {last} ({ends[:7]}), tree {tree}')
    print(f'{len(changed)} file(s) changed: ' + (', '.join(f'{len(kinds[kind])} {kind}' for kind in KINDS if kinds[kind]) or 'none'))
    if held:
        if not changed:
            decision = 'Nothing changed. There is nothing to look at.'
        elif len(kinds['words']) == len(changed):
            decision = 'WORDS ALONE. The Inspector who held it looks: the changed lines against the ground, & the document checker.\n' \
                       'A changed command is run once, on a machine of the cell that already stands where the line says. Nothing is installed for it.'
        elif len(kinds['words']) + len(kinds['an approval']) == len(changed):
            decision = 'APPROVALS. The Inspector who held it looks: approval_check.py on the corrected tree, & the changed lines of any document. Nothing is installed for it.'
        elif not kinds['code'] and not kinds['set up'] and not kinds['a page']:
            decision = 'A TOOL. The Inspector who held it looks at the tool: it passes, & it fails on a planted fault. Nothing else is run.'
        else:
            decision = 'CODE. The Inspector who held it: the cell\'s part (inspect.py), these files\' diff, & each ground\'s own check, seen to fail on the held final.\n' \
                       'What these files do not touch is not read, tried or traced again.'
    else:
        work = ['the cell\'s part (inspect.py)', 'read the diff', 'try what is new', 'read what this version says', 'trace it']
        if kinds['a page']:
            work.append('the registered browser & HTML checks, because a page changed')
        elif any(BROWSER.search(entry['path']) for entry in kinds['code']):
            work.append('the registered browser checks, because what signs a user in or reads a request changed')
        decision = 'Look at: ' + ', '.join(work) + '.'
        if kinds['set up']:
            decision += '\nWhat installs or updates changed, so read the install & upgrade lines of the cell\'s part first.'
        else:
            decision += '\nNothing that installs or updates changed, so a PASS of the cell\'s install & upgrade is all they need.'
        pipelines = sorted({match.group(1) for entry in changed if entry['kind'] != 'words'
                            for match in [re.search(r'(?:^|/)Pipelines/([^/]+)/(?:pipeline|[a-z]+-cli)\.php$', entry['path'])] if match})
        if pipelines:
            decision += '\nPipelines whose code changed: ' + ', '.join(pipelines) + '. Convert with each once.'
    print('\n' + decision)
    if quiet:
        return 0
    for kind in reversed(KINDS):
        say_files(changed, kind)
    if not held:
        unsaid = grouped([entry for entry in changed if entry['kind'] != 'words' and not said_in(entry['path'], changelog)])
        print(f'\nNot named in the CHANGELOG\'s new lines: {len(unsaid)}' + (', to explain or to find' if unsaid else ''))
        for name, entries in unsaid.items():
            print(f'  {name}' + (f', in {len(entries)} folders' if len(entries) > 1 else ''))
    return 0


if __name__ == '__main__':
    # Reading only the first lines of what this says is no error.
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    sys.exit(main(sys.argv[1:]))
