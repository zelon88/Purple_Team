#!/usr/bin/env python3
# Purple Team record check.
# Fails when a record's ID is used twice, or when a record no longer says what it said when it was made.
# A record is a Markdown file under RECORDS/ with an **ID:** line. Its identity is its heading & its
# **ID:**, **Title:**, **Opened:** & **Date:** lines, as the commit that added the file wrote them.
# Notes, a new Status or a new Result may be added later. The identity may not change.
# An embargoed stub's heading & title may change when the record is published in full.
#
# Usage:  python3 TOOLS/record_check.py [repository root]
#
# Exit 0: every ID is used once, & every record keeps its identity.
# Exit 1: an ID is used twice, a file is named for another ID, or a record's identity changed.
# Exit 2: the root is not a git repository, or its history could not be read.

import os
import re
import subprocess
import sys

FIELD = re.compile(r'^\*\*(ID|Title|Opened|Date|Status):\*\*\s*(.*?)\s*$')
IDENTITY = ('ID', 'Title', 'Opened', 'Date')


def readIdentity(text):
  lines = text.splitlines()
  identity = {'Heading': lines[0].strip() if lines else ''}
  for line in lines[:30]:
    match = FIELD.match(line)
    if match and match.group(1) not in identity:
      identity[match.group(1)] = match.group(2)
  return identity


def git(repoRoot, *arguments):
  return subprocess.run(['git', '-C', repoRoot] + list(arguments), capture_output=True, text=True, check=True).stdout


def main():
  repoRoot = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
  recordsRoot = os.path.join(repoRoot, 'RECORDS')
  if not os.path.isdir(recordsRoot):
    print('No RECORDS folder at ' + repoRoot, file=sys.stderr)
    return 2
  try:
    git(repoRoot, 'rev-parse', '--verify', 'HEAD')
    if git(repoRoot, 'rev-parse', '--is-shallow-repository').strip() == 'true':
      print('The history is shallow, so a record\'s first version cannot be read. Fetch the full history.', file=sys.stderr)
      return 2
  except (OSError, subprocess.CalledProcessError):
    print('No git history at ' + repoRoot, file=sys.stderr)
    return 2
  checked, failures, owners = 0, 0, {}
  for folder, dirs, names in os.walk(recordsRoot):
    for name in sorted(names):
      if not name.endswith('.md'):
        continue
      path = os.path.join(folder, name)
      relative = os.path.relpath(path, repoRoot).replace(os.sep, '/')
      with open(path, 'r', encoding='utf-8', errors='replace') as handle:
        now = readIdentity(handle.read())
      if 'ID' not in now or name.startswith('TEMPLATE'):
        continue
      checked += 1
      recordId = now['ID']
      if recordId in owners:
        print('FAIL  ' + relative + '  Uses ' + recordId + ', which ' + owners[recordId] + ' already uses. An ID is never reused: give one of them the next free number.')
        failures += 1
      owners.setdefault(recordId, relative)
      if not (name[:-3] == recordId or name.startswith(recordId + '_')):
        print('FAIL  ' + relative + '  Is named for another ID than its own, ' + recordId + '.')
        failures += 1
      added = git(repoRoot, 'log', '--diff-filter=A', '--format=%H', '--', relative).split()
      if not added:
        continue
      try:
        first = readIdentity(git(repoRoot, 'show', added[-1] + ':' + relative))
      except subprocess.CalledProcessError:
        continue
      fields = list(IDENTITY)
      if first.get('Status', '').upper() != 'EMBARGOED':
        fields.insert(0, 'Heading')
      else:
        fields.remove('Title')
      for field in fields:
        if field in first and now.get(field) != first[field]:
          print('FAIL  ' + relative + '  Its ' + field + ' was "' + first[field] + '" when ' + added[-1][:7] + ' made it, & is now "' + str(now.get(field)) + '". A record is never rewritten: restore it, & append a dated correction.')
          failures += 1
  print(str(checked) + ' record(s) checked, ' + str(failures) + ' failure(s).')
  return 1 if failures else 0


if __name__ == '__main__':
  sys.exit(main())
