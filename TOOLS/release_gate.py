#!/usr/bin/env python3
# Purple Team release gate.
# Run on a release pull request in a product repository, before the Owner merges it.
# It checks the facts a merge must not get ahead of, & it checks that the Owner's acceptance
# is written down rather than ticked.
#
# Usage:  python3 TOOLS/release_gate.py <Product> <version> [--pr-body <file>] [--purple-team <root>]
#
#   <Product>        As the release records name it, for example HRProprietary.
#   <version>        For example 5.1.4 or v5.1.4.
#   --pr-body        The pull request's description, as a file. Without it, only the records are checked.
#   --purple-team    A checkout of zelon88/Purple_Team. Defaults to the repository this tool is in.
#
# Exit 0: the release may be merged.
# Exit 1: something is missing. Every line says what.
# Exit 2: the tool could not run.
#
# What it cannot do: prove the Owner tested anything. It can only require that the Owner says,
# in their own words, what they tested. That statement becomes part of the release's record.

import os
import re
import sys

MIN_ACCEPTANCE = 40
PLACEHOLDER = 'Describe, in your own words'


# Return the value of one bold field, such as **Result:**, or None.
def field(text, name):
  match = re.search(r'^\*\*' + re.escape(name) + r':\*\*\s*(.+)$', text, re.MULTILINE)
  return match.group(1).strip() if match else None


# Return the value of the last such field, or None. A re-inspection appends a new decision.
def lastField(text, name):
  matches = re.findall(r'^\*\*' + re.escape(name) + r':\*\*\s*(.+)$', text, re.MULTILINE)
  return matches[-1].strip() if matches else None


# Check the release record. Return a list of problems.
def checkRecord(root, product, version):
  path = os.path.join(root, 'RECORDS', 'RELEASES', 'REL-' + product + '-v' + version + '.md')
  if not os.path.isfile(path):
    return ['No release record at RECORDS/RELEASES/REL-' + product + '-v' + version + '.md. Have the release inspected under WI-003 first.']
  with open(path, 'r', encoding='utf-8', errors='replace') as handle:
    text = handle.read()
  result = lastField(text, 'Result') or ''
  if not result.upper().startswith('PASS'):
    return ['REL-' + product + '-v' + version + ' says "' + result + '", not PASS. Lift its hold by correction or by a written concession first.']
  return []


# Check for an open hold on this product & version. Return a list of problems.
def checkHolds(root, product, version):
  problems = []
  folder = os.path.join(root, 'RECORDS', 'HOLDS')
  if not os.path.isdir(folder):
    return problems
  for name in sorted(os.listdir(folder)):
    if not re.match(r'HOLD-\d{4}', name):
      continue
    with open(os.path.join(folder, name), 'r', encoding='utf-8', errors='replace') as handle:
      text = handle.read()
    status = (field(text, 'Status') or '').upper()
    held = field(text, 'Product') or ''
    if status.startswith('OPEN') and product.lower() in held.lower() and re.search(r'v?' + re.escape(version) + r'\b', held):
      problems.append(name[:-3] + ' is open on ' + product + ' v' + version + '. A held release is not merged.')
  return problems


# Check the pull request description. Return a list of problems.
def checkBody(text):
  problems = []
  unticked = re.findall(r'^\s*[-*] \[ \] (.+)$', text, re.MULTILINE)
  for item in unticked:
    problems.append('Not ticked: ' + item.strip() + ' Tick it, or say in the description why it does not apply.')
  if not re.search(r'^\s*[-*] \[[ xX]\] ', text, re.MULTILINE):
    problems.append('The checklist is missing. Use the release pull request template.')
  section = re.search(r'^#+\s*Owner acceptance[^\n]*\n(.*?)(?=^#+\s|\Z)', text, re.MULTILINE | re.DOTALL)
  if section is None:
    problems.append('The "Owner acceptance" section is missing. Use the release pull request template.')
  else:
    words = re.sub(r'<!--.*?-->', '', section.group(1), flags=re.DOTALL).strip()
    if PLACEHOLDER in words or len(words) < MIN_ACCEPTANCE:
      problems.append('Owner acceptance is empty or still the template text. Write what you tested by hand, in your own words.')
  return problems


def main():
  args = sys.argv[1:]
  body = None
  root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
  try:
    if '--pr-body' in args:
      index = args.index('--pr-body')
      body = args[index + 1]
      del args[index:index + 2]
    if '--purple-team' in args:
      index = args.index('--purple-team')
      root = args[index + 1]
      del args[index:index + 2]
  except IndexError:
    args = []
  if len(args) != 2 or any(arg.startswith('-') for arg in args):
    print('Usage: python3 TOOLS/release_gate.py <Product> <version> [--pr-body <file>] [--purple-team <root>]', file=sys.stderr)
    return 2
  product, version = args[0], args[1].lstrip('vV')
  if not re.fullmatch(r'\d+\.\d+\.\d+', version) or not os.path.isdir(os.path.join(root, 'RECORDS')):
    print('Cannot run: give a version like 5.1.4, & a Purple_Team checkout that has RECORDS/.', file=sys.stderr)
    return 2
  problems = checkRecord(root, product, version) + checkHolds(root, product, version)
  if body is not None:
    try:
      with open(body, 'r', encoding='utf-8', errors='replace') as handle:
        problems += checkBody(handle.read())
    except OSError as error:
      print('Cannot read the pull request description: ' + str(error), file=sys.stderr)
      return 2
  for problem in problems:
    print('FAIL  ' + problem)
  if not problems:
    print('PASS  ' + product + ' v' + version + ' may be merged.')
  return 1 if problems else 0


if __name__ == '__main__':
  sys.exit(main())
