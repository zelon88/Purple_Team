#!/usr/bin/env python3
# Purple Team link check.
# Fails when a relative link in any Markdown file of this repository leads to nothing.
#
# Usage:  python3 TOOLS/link_check.py [repository root]
#
# Exit 0: every relative link resolves.
# Exit 1: a link leads nowhere.
# Exit 2: the root could not be read.

import os
import re
import sys

LINK = re.compile(r'\]\(([^)\s]+)\)')


def main():
  repoRoot = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
  if not os.path.isdir(repoRoot):
    print('No repository at ' + repoRoot, file=sys.stderr)
    return 2
  checked, failures = 0, 0
  for folder, dirs, names in os.walk(repoRoot):
    dirs[:] = [name for name in dirs if name != '.git']
    for name in sorted(names):
      if not name.endswith('.md'):
        continue
      path = os.path.join(folder, name)
      with open(path, 'r', encoding='utf-8', errors='replace') as handle:
        text = handle.read()
      for target in LINK.findall(text):
        if re.match(r'^[a-z]+:', target) or target.startswith('#'):
          continue
        checked += 1
        if not os.path.exists(os.path.normpath(os.path.join(folder, target.split('#', 1)[0]))):
          print('FAIL  ' + os.path.relpath(path, repoRoot) + '  Links to ' + target + ', which does not exist. Fix the link or add the file.')
          failures += 1
  print(str(checked) + ' link(s) checked, ' + str(failures) + ' failure(s).')
  return 1 if failures else 0


if __name__ == '__main__':
  sys.exit(main())
