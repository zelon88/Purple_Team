#!/usr/bin/env python3
"""Holds this repository's controlled documents to the Quality Manual, section 4: each in its folder, with its header, & in the index that lists it.

Usage:
    python3 TOOLS/document_check.py [repository root]

It fails when
    a document's ID is not its file's, is another's too, or does not belong in its folder;
    a header lacks a field its kind has, or its Status is no word its kind uses;
    a document in force does not say since when, or one that was superseded does not say by what;
    the document register, or the work orders' or aspirations' README, leaves a document out, lists one there is none of, or gives another status.

It reads headers & tables, & not what a document says. Whether a procedure is what we do is for a person.
Exit 0: clean. 1: a finding. 2: it could not run.
"""
import os
import re
import sys

DOCUMENT = ('DRAFT', 'EFFECTIVE', 'SUPERSEDED')
# Each kind: its folder, the statuses it may have, the fields its header needs, & the page that lists every one of them.
KINDS = {
    'QM': ('.', DOCUMENT, ('Owner',), 'REGISTERS/DOCUMENT_REGISTER.md'),
    'SOP': ('SOP', DOCUMENT, ('Owner',), 'REGISTERS/DOCUMENT_REGISTER.md'),
    'WI': ('WI', DOCUMENT, ('Owner',), 'REGISTERS/DOCUMENT_REGISTER.md'),
    'CTL': ('CONTROLS', DOCUMENT, ('Owner',), 'REGISTERS/DOCUMENT_REGISTER.md'),
    'REG': ('REGISTERS', DOCUMENT, ('Owner',), 'REGISTERS/DOCUMENT_REGISTER.md'),
    'WO': ('WORK_ORDERS', ('READY', 'IN PROGRESS', 'DONE', 'CLOSED'), ('For', 'Size', 'Opened'), 'WORK_ORDERS/README.md'),
    'ASP': ('ASPIRATIONS', ('IDEA', 'SHAPED', 'READY', 'DONE', 'CLOSED'), ('Product',), 'ASPIRATIONS/README.md'),
    'MN': ('MEETINGS', None, ('Date', 'Present'), None),
}
# A register's page is named for what it holds, & a README stands for its folder, so only these kinds carry their ID in the file's name.
NAMED = ('SOP', 'WI', 'WO', 'ASP', 'MN')


def fields_of(text):
    """The header's fields: what stands between the title & the first line of prose or the next heading."""
    fields = {}
    for line in text.splitlines()[1:]:
        match = re.match(r'\*\*([A-Z][A-Za-z ]*):\*\*\s*(.*)$', line)
        if match:
            fields.setdefault(match.group(1), match.group(2).strip())
        elif line.strip():
            break
    return fields


def documents(root):
    """Every file that ought to be a controlled document: its path, & the kind its folder asks for."""
    found = []
    for kind, (folder, _, _, _) in KINDS.items():
        if folder == '.':
            found.append(('QUALITY_MANUAL.md', kind))
            continue
        for place, _, names in sorted(os.walk(os.path.join(root, folder))):
            for name in sorted(names):
                path = os.path.relpath(os.path.join(place, name), root).replace(os.sep, '/')
                if not name.endswith('.md') or name == 'TEMPLATE.md':
                    continue
                # Beneath REGISTERS only a folder's own page is a document. The rest are the entries it holds.
                if kind == 'REG' and path.count('/') > 1 and name != 'README.md':
                    continue
                if kind not in ('REG',) and name == 'README.md':
                    continue
                found.append((path, kind))
    return found


def listed(root, page):
    """What a page's tables say of each document they link: its ID, the file the link leads to, & the last column that is a status."""
    rows = {}
    words = {status for _, statuses, _, _ in KINDS.values() if statuses for status in statuses}
    with open(os.path.join(root, page), encoding='utf-8') as handle:
        for line in handle:
            match = re.match(r'\|\s*\[([A-Z]+-\d+)\]\(([^)]+)\)\s*\|', line)
            if match:
                cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
                status = next((cell for cell in reversed(cells) if cell in words), '')
                path = os.path.normpath(os.path.join(os.path.dirname(page), match.group(2))).replace(os.sep, '/')
                rows[match.group(1)] = (path, status)
    return rows


def main(arguments):
    root = os.path.abspath(arguments[0]) if arguments else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if len(arguments) > 1 or not os.path.isfile(os.path.join(root, 'QUALITY_MANUAL.md')):
        print('document_check: name the root of this repository, which holds QUALITY_MANUAL.md.', file=sys.stderr)
        return 2
    failures, seen, pages = [], {}, {}
    try:
        for page in sorted({page for _, _, _, page in KINDS.values() if page}):
            pages[page] = listed(root, page)
        for path, kind in documents(root):
            folder, statuses, needed, page = KINDS[kind]
            with open(os.path.join(root, path), encoding='utf-8') as handle:
                text = handle.read()
            fields = fields_of(text)
            identity = fields.get('ID', '')
            if not text.startswith('# '):
                failures.append(f'{path}  Does not begin with its title, on a line that starts with "# ".')
            if not re.fullmatch(kind + r'-\d{3,4}', identity):
                failures.append(f'{path}  Its ID is "{identity or "missing"}". A document in {folder} has one that begins {kind}-. Give it one, or move it to its own folder.')
                continue
            if identity in seen:
                failures.append(f'{path}  Has the ID of {seen[identity]}, {identity}. A number is never used twice.')
            seen[identity] = path
            if kind in NAMED and not re.match(re.escape(identity) + r'(_|\.md$)', os.path.basename(path)):
                failures.append(f'{path}  Is named for another ID than its own, {identity}.')
            if kind in NAMED and not text.startswith(f'# {identity} '):
                failures.append(f'{path}  Its title does not begin with its ID, {identity}.')
            for field in needed:
                if not fields.get(field):
                    failures.append(f'{path}  Its header has no {field}.')
            status = fields.get('Status', '')
            if statuses and status not in statuses:
                failures.append(f'{path}  Its Status is "{status or "missing"}". Use one of: {", ".join(statuses)}.')
            if status == 'EFFECTIVE' and not re.match(r'\d{4}-\d{2}-\d{2}', fields.get('Effective', '')):
                failures.append(f'{path}  Is EFFECTIVE, & does not say since when. Add **Effective:** & the date the Owner approved it.')
            if status == 'SUPERSEDED' and '](' not in ' '.join(fields.values()):
                failures.append(f'{path}  Is SUPERSEDED, & its header links to nothing that replaces it.')
            if page:
                row = pages[page].pop(identity, None)
                if row is None:
                    failures.append(f'{page}  Does not list {identity}. Add a row for {path}.')
                elif row[0] != path:
                    failures.append(f'{page}  Lists {identity} at {row[0]}. It is at {path}.')
                elif row[1] != status:
                    failures.append(f'{page}  Says {identity} is {row[1] or "nothing"}. Its own header says {status}.')
        for page, rows in pages.items():
            for identity, (path, _) in sorted(rows.items()):
                kind = identity.split('-')[0]
                if kind in KINDS and KINDS[kind][3] == page:
                    failures.append(f'{page}  Lists {identity} at {path}, & no such document is there.')
    except OSError as reason:
        print(f'document_check: {reason}', file=sys.stderr)
        return 2
    for failure in failures:
        print('FAIL  ' + failure)
    print(f'{len(seen)} controlled document(s) checked, {len(failures)} failure(s).')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
