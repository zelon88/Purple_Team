#!/usr/bin/env python3
# weekly_lists.py: the Monday lists of SOP-006 *Weekly & monthly*, ASP-0017.
#
# Four lists, read from this repository & the products' public tags:
#   1. records whose last word leaves something to the Owner;
#   2. open NCRs, holds, CAPAs & audits, & work orders in progress, with no dated note
#      for 14 days. A heading that starts with a date, as audits write theirs, is a dated note;
#   3. calibrations in the tool registers that expire within 60 days, or have;
#   4. tags with no passing release record, & passing release records with no tag.
#      A hold released by correction or by concession counts as passing. A missing tag
#      is explained where its own release record says "no tag for this release", "No tag
#      is planned" or "**Tag:** none", or where it or any record or meeting that names the
#      product says "no tag for v<version>", "v<version> was never tagged" or
#      "v<version>'s tag is superseded".
#
# They warn, & never block. It changes nothing.
#
# Usage:
#   python3 TOOLS/weekly_lists.py [repository] [--today YYYY-MM-DD] [--tags FILE]
#                                 [--quiet-days N] [--expiry-days N]
#
#   --tags FILE  lines of "<Product> <tag>", in place of asking each product's
#                repository with git ls-remote. The tests use it.
#
# Exit 0 when every list is empty, 1 when any holds something, 2 when it could not run.

import argparse
import datetime
import os
import re
import subprocess
import sys

DATED_NOTE = re.compile(r'^(?:#{2,6} )?(\d{4}-\d{2}-\d{2})(?:, |:|\s*$)')
HEADER_DATE = re.compile(r'^\*\*[A-Za-z ]+:\*\*\s*(\d{4}-\d{2}-\d{2})\b')
STATUS = re.compile(r'^\*\*Status:\*\*\s*([A-Z][A-Z ]*[A-Z])')
TITLE = re.compile(r'^# (\S+)\s+(.*)')
FIELD = re.compile(r'^\*\*[A-Za-z ,&]+:\*\*')
HOLD_PRODUCT = re.compile(r'^\*\*Product:\*\*\s*([A-Za-z0-9_]+)[^\n]*?\bv(\d+(?:\.\d+)+)')
# A sentence ends at . ! or ?, & at as many as three closing quotes, brackets or bold marks after it.
SENTENCE_END = re.compile('|'.join(r'(?<=[.!?]' + r'["\'\u201d\u2019)\]*]' * count + r')\s+' for count in range(4)) + r'|\n')
WAITING = [
    re.compile(r"\bthe Owner's to (say|decide|choose|set)\b"),
    re.compile(r"\bfor the Owner to (decide|say|choose|approve|set)\b"),
    re.compile(r"\bawaiting the Owner\b"),
    re.compile(r"\bwaits? (for|on) the Owner\b"),
    re.compile(r"\bTo the Owner\b"),
]
VERSION = re.compile(r'^v?(\d+(?:\.\d+)+)$')
RELEASE_FILE = re.compile(r'^REL-([A-Za-z0-9_]+)-v(\d+(?:\.\d+)+)\.md$')
RESULT = re.compile(r'^\*\*Result:\*\*\s*([A-Z]+)')
UNTAGGED_OWN = re.compile(r'\bno tag for this (release|version)\b|\bNo tag is planned\b|^\*\*Tag:\*\*\s*none\b', re.I | re.M)


def untaggedWords(version):
    """The words that say a version has no tag, & why it may not."""
    dotted = re.escape(version)
    return re.compile(r'\bno tag for v' + dotted + r'\b|\bv' + dotted + r' (is|was) (never|not) tagged\b'
                      r'|\bv' + dotted + r"['\u2019]s (own )?tag is superseded\b", re.I)

# What each kind of record is, where it lives, & which of its statuses are open.
KINDS = [
    ('NCR', 'RECORDS/NCR', 'NCR-', {'OPEN'}, True),
    ('Hold', 'RECORDS/HOLDS', 'HOLD-', {'OPEN'}, True),
    ('CAPA', 'RECORDS/CAPA', 'CAPA-', {'OPEN'}, True),
    ('Audit', 'RECORDS/AUDITS', 'AUD-', {'OPEN'}, True),
    ('Work order', 'WORK_ORDERS', 'WO-', {'READY', 'IN PROGRESS'}, False),
    ('Aspiration', 'ASPIRATIONS', 'ASP-', {'IDEA', 'SHAPED', 'READY'}, False),
]


def fail(message):
    print('weekly_lists: ' + message, file=sys.stderr)
    sys.exit(2)


def read(path):
    with open(path, encoding='utf-8') as handle:
        return handle.read()


def asDate(text):
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        return None


def records(root):
    """Yield one dict for each record of a kind above, with what the lists need."""
    for kind, folder, prefix, openStatuses, quietWatched in KINDS:
        where = os.path.join(root, folder)
        if not os.path.isdir(where):
            continue
        for name in sorted(os.listdir(where)):
            if not (name.startswith(prefix) and name.endswith('.md')):
                continue
            text = read(os.path.join(where, name))
            lines = text.splitlines()
            status, title, ident = '', '', name[:-3]
            dates, lastNote = [], None
            for number, line in enumerate(lines):
                match = TITLE.match(line)
                if match and not title:
                    title = match.group(2).strip()
                match = STATUS.match(line)
                if match and not status:
                    status = match.group(1).strip()
                match = DATED_NOTE.match(line)
                if match:
                    lastNote = number
                    day = asDate(match.group(1))
                    if day:
                        dates.append(day)
                elif number < 15:
                    match = HEADER_DATE.match(line)
                    if match:
                        day = asDate(match.group(1))
                        if day:
                            dates.append(day)
            lastWord = '\n'.join(lines[lastNote:] if lastNote is not None else lines)
            yield {
                'kind': kind, 'id': ident.split('_')[0], 'file': os.path.join(folder, name),
                'title': title, 'status': status, 'open': status in openStatuses,
                'watched': quietWatched or status == 'IN PROGRESS',
                'last': max(dates) if dates else None, 'lastWord': lastWord,
            }


def waitingSentence(text):
    """The first sentence of a record's last word that leaves something to the Owner.
    A header's field, such as **Answers:**, describes the record & is not read."""
    prose = '\n'.join(line for line in text.splitlines() if not FIELD.match(line))
    for sentence in SENTENCE_END.split(prose):
        if any(pattern.search(sentence) for pattern in WAITING):
            return sentence.replace('**', '').strip().lstrip('-* ').strip()
    return None


def calibrations(root, today, days):
    """Rows of the tool registers' tables whose calibration expires within the days, or has."""
    found = []
    folder = os.path.join(root, 'REGISTERS', 'TOOLS')
    if not os.path.isdir(folder):
        return found
    for name in sorted(os.listdir(folder)):
        if not (name.startswith('TR-') and name.endswith('.md')):
            continue
        columns = None
        for line in read(os.path.join(folder, name)).splitlines():
            if not line.startswith('|'):
                columns = None
                continue
            cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
            if columns is None:
                if 'ID' in cells and 'Status' in cells and 'Expires' in cells:
                    columns = {cell: index for index, cell in enumerate(cells)}
                continue
            if set(''.join(cells)) <= set(':- '):
                continue
            if len(cells) <= max(columns.values()):
                continue
            status, expires = cells[columns['Status']], cells[columns['Expires']]
            day = asDate(expires)
            if status == 'EXPIRED' or (status == 'CALIBRATED' and day and (day - today).days <= days):
                found.append((cells[columns['ID']], name[:-3], status, expires))
    return found


def versionKey(text):
    return tuple(int(part) for part in text.split('.'))


def releasedByHold(root):
    """{(product, version)} that a hold names & has released, by correction or by concession."""
    found = set()
    folder = os.path.join(root, 'RECORDS', 'HOLDS')
    if not os.path.isdir(folder):
        return found
    for name in os.listdir(folder):
        if not (name.startswith('HOLD-') and name.endswith('.md')):
            continue
        status, product = '', None
        for line in read(os.path.join(folder, name)).splitlines():
            match = STATUS.match(line)
            if match and not status:
                status = match.group(1)
            match = HOLD_PRODUCT.match(line)
            if match and product is None:
                product = (match.group(1), match.group(2))
        if status.startswith('RELEASED') and product:
            found.add(product)
    return found


def releaseRecords(root):
    """{product: {version: (result, the record's text)}} from the release records.
    A record re-inspected holds one **Result:** for each inspection, & the last is its decision."""
    found = {}
    folder = os.path.join(root, 'RECORDS', 'RELEASES')
    if not os.path.isdir(folder):
        return found
    holds = releasedByHold(root)
    for name in os.listdir(folder):
        match = RELEASE_FILE.match(name)
        if not match:
            continue
        product, version = match.group(1), match.group(2)
        text = read(os.path.join(folder, name))
        results = [found_result.group(1) for found_result in map(RESULT.match, text.splitlines()) if found_result]
        result = results[-1] if results else ''
        if result != 'PASS' and (product, version) in holds:
            result = 'PASS'
        found.setdefault(product, {})[version] = (result, text)
    return found


def recordTexts(root):
    """Every record & meeting, which may say why a version has no tag."""
    found = []
    for folder in ('RECORDS', 'MEETINGS'):
        for where, _, names in os.walk(os.path.join(root, folder)):
            found += [read(os.path.join(where, name)) for name in sorted(names) if name.endswith('.md')]
    return found


def untaggedExplained(product, version, ownText, texts):
    """True where a record says why this version has no tag."""
    words = untaggedWords(version)
    if UNTAGGED_OWN.search(ownText) or words.search(ownText):
        return True
    return any(product in text and words.search(text) for text in texts)


def tagsFromFile(path):
    found = {}
    for line in read(path).splitlines():
        parts = line.split()
        if len(parts) == 2:
            found.setdefault(parts[0], set()).add(parts[1])
    return found


def tagsFromGit(product):
    run = subprocess.run(
        ['git', 'ls-remote', '--tags', 'https://github.com/zelon88/' + product],
        capture_output=True, text=True, timeout=120)
    if run.returncode != 0:
        return None
    return {line.split('refs/tags/', 1)[1].replace('^{}', '')
            for line in run.stdout.splitlines() if 'refs/tags/' in line}


def mismatches(root, tagFile):
    """Tags with no passing release record, & passing records with no tag."""
    found = []
    released = releaseRecords(root)
    texts = None
    fromFile = tagsFromFile(tagFile) if tagFile else None
    for product in sorted(released):
        tags = fromFile.get(product, set()) if fromFile is not None else tagsFromGit(product)
        if tags is None:
            found.append((product, '', 'its tags could not be read'))
            continue
        versions = {VERSION.match(tag).group(1) for tag in tags if VERSION.match(tag)}
        first = min(released[product], key=versionKey)
        for version in sorted(versions, key=versionKey):
            if versionKey(version) >= versionKey(first) and released[product].get(version, ('', ''))[0] != 'PASS':
                found.append((product, 'v' + version, 'tagged, & no release record passes it, nor a hold releases it'))
        for version, (result, ownText) in sorted(released[product].items(), key=lambda item: versionKey(item[0])):
            if result == 'PASS' and version not in versions:
                texts = recordTexts(root) if texts is None else texts
                if not untaggedExplained(product, version, ownText, texts):
                    found.append((product, 'v' + version, 'it passed, & it has no tag, & no record says why'))
    return found


def table(header, rows):
    out = ['| ' + ' | '.join(header) + ' |', '| ' + ' | '.join(':---' for _ in header) + ' |']
    out += ['| ' + ' | '.join(str(cell).replace('|', '\\|') for cell in row) + ' |' for row in rows]
    return out


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    parser = argparse.ArgumentParser(description='The Monday lists. They warn, & never block.')
    parser.add_argument('repository', nargs='?', default=here)
    parser.add_argument('--today')
    parser.add_argument('--tags')
    parser.add_argument('--quiet-days', type=int, default=14)
    parser.add_argument('--expiry-days', type=int, default=60)
    options = parser.parse_args()

    root = options.repository
    if not (os.path.isdir(os.path.join(root, 'RECORDS')) and os.path.isdir(os.path.join(root, 'WORK_ORDERS'))):
        fail(root + ' holds no RECORDS & WORK_ORDERS. Name the root of this repository.')
    today = asDate(options.today) if options.today else datetime.date.today()
    if today is None:
        fail('--today takes a date as YYYY-MM-DD.')
    if options.tags and not os.path.isfile(options.tags):
        fail('--tags names no file: ' + options.tags)

    every = list(records(root))
    waiting = [(item['id'], item['kind'], item['status'], waitingSentence(item['lastWord']))
               for item in every if item['open'] and waitingSentence(item['lastWord'])]
    quiet = [(item['id'], item['kind'], item['status'],
              item['last'].isoformat() if item['last'] else 'none',
              (today - item['last']).days if item['last'] else '')
             for item in every if item['open'] and item['watched']
             and (item['last'] is None or (today - item['last']).days > options.quiet_days)]
    expiring = calibrations(root, today, options.expiry_days)
    tags = mismatches(root, options.tags)

    out = ['# Weekly lists, ' + today.isoformat(), '',
           'SOP-006 *Weekly & monthly*. They warn, & never block. Each list says what to do with it.', '']
    out += ['## Waiting on the Owner: %d' % len(waiting), '',
            'Open records whose last word leaves something to the Owner. Bring each to him, or write down his word.', '']
    out += table(['Record', 'Kind', 'Status', 'Its last word'], waiting) if waiting else ['None.']
    out += ['', '## Gone quiet: %d' % len(quiet), '',
            'Open NCRs, holds, CAPAs & audits, & work orders in progress, with no dated note for %d days. Note where each stands, or close it.' % options.quiet_days, '']
    out += table(['Record', 'Kind', 'Status', 'Last dated', 'Days'], quiet) if quiet else ['None.']
    out += ['', '## Calibrations that expire within %d days, or have: %d' % (options.expiry_days, len(expiring)), '',
            'Calibrate each again under SOP-007 before it expires, or say why it may lapse.', '']
    out += table(['Tool', 'Register', 'Status', 'Expires'], expiring) if expiring else ['None.']
    out += ['', '## Tags & release records that do not match: %d' % len(tags), '',
            'A tag needs a release record that passes it, & a passing record needs its tag. Find out which is missing, & why.', '']
    out += table(['Product', 'Version', 'What'], tags) if tags else ['None.']
    print('\n'.join(out))
    return 1 if (waiting or quiet or expiring or tags) else 0


if __name__ == '__main__':
    sys.exit(main())
