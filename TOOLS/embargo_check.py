#!/usr/bin/env python3
# Purple Team check that nothing of ours is kept behind a stub.
# A finding in our own products is recorded here in full, the day it is known: SOP-002.
# Until 2026-12-23 a finding could stand here as an embargoed stub that said nothing. This check fails where one does.
#
# Usage:  python3 TOOLS/embargo_check.py [repository root]
#
# Exit 0: no record is a stub.
# Exit 1: a record is. Write it in full: what is wrong, which versions, who it reaches & what to do.
# Exit 2: the records folder could not be read.
#
# It cannot see a record nobody wrote. A flaw we reported to another project has no record here until its day comes, & is on
# the list SOP-002 names.

import os
import re
import sys

STUB_STATUS = re.compile(r'^\*\*Status:\*\*\s*EMBARGOED\b', re.MULTILINE | re.IGNORECASE)
STUB_NOTICE = re.compile(r'^> Embargoed\.', re.MULTILINE | re.IGNORECASE)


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
      checked += 1
      if STUB_STATUS.search(text) or STUB_NOTICE.search(text):
        print('FAIL  ' + os.path.relpath(path, repoRoot) + '  Is a stub. Record it in full, under SOP-002.')
        failures += 1
  print(str(checked) + ' record(s) checked, ' + str(failures) + ' kept behind a stub.')
  return 1 if failures else 0


if __name__ == '__main__':
  sys.exit(main())
