#!/usr/bin/env python3
# Purple Team embargo check.
# This repository is public. A record about a vulnerability still under coordinated
# disclosure may exist here only as a stub. This check fails if an embargoed record
# carries anything beyond the stub's allowed fields.
#
# Usage:  python3 TOOLS/embargo_check.py [repository root]
#
# Exit 0: every embargoed record is a clean stub.
# Exit 1: an embargoed record holds text it must not.
# Exit 2: the records folder could not be read.
#
# This is a convenience layer, not a boundary. The boundary is that embargoed detail
# never enters this repository. Run this before every commit anyway.

import os
import re
import sys

EMBARGO_LINE = re.compile(r'^\*\*Status:\*\*\s*EMBARGOED\s*$', re.MULTILINE)
ALLOWED_FIELDS = (
  'ID', 'Title', 'Status', 'Opened', 'Owner', 'Products',
  'Private record', 'Release condition', 'Linked',
)
FIELD_LINE = re.compile(r'^\*\*(' + '|'.join(re.escape(field) for field in ALLOWED_FIELDS) + r'):\*\*')
STUB_NOTICE = '> Embargoed. Details will be published here when the owner releases them.'
HEADING_LINE = re.compile(r'^# [A-Z]+-\d{4}$')


# Return the list of lines in an embargoed record that are not allowed.
def offendingLines(text):
  offending = []
  for number, line in enumerate(text.splitlines(), 1):
    stripped = line.strip()
    if not stripped or HEADING_LINE.match(stripped) or stripped == STUB_NOTICE:
      continue
    if FIELD_LINE.match(stripped):
      continue
    offending.append((number, stripped))
  return offending


def main():
  repoRoot = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
  recordsRoot = os.path.join(repoRoot, 'RECORDS')
  if not os.path.isdir(recordsRoot):
    print('No RECORDS folder at ' + recordsRoot, file=sys.stderr)
    return 2
  checked, failures = 0, 0
  for folder, _, names in os.walk(recordsRoot):
    for name in sorted(names):
      if not name.endswith('.md'):
        continue
      path = os.path.join(folder, name)
      with open(path, 'r', encoding='utf-8', errors='replace') as handle:
        text = handle.read()
      if not EMBARGO_LINE.search(text):
        continue
      checked += 1
      rel = os.path.relpath(path, repoRoot)
      for number, line in offendingLines(text):
        print('FAIL  ' + rel + ':' + str(number) + '  Not allowed in an embargoed stub. Move it to the private record: ' + line[:80])
        failures += 1
  print(str(checked) + ' embargoed record(s) checked, ' + str(failures) + ' failure(s).')
  return 1 if failures else 0


if __name__ == '__main__':
  sys.exit(main())
