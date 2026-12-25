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


# Say whether a hold's Product line names this version. 1.2.3 is named by v1.2.3, 1.2.3, v1.2.3r or v1.2.3-final,
# & not by v11.2.3, v1.2.30 or v1.2.3.4.
def namesVersion(held, version):
  return re.search(r'(?<![\d.])v?' + re.escape(version) + r'(?!\d|\.\d)', held) is not None


# Find the hold whose written concession lets a held version out. Return its ID, or None, & what is wrong with it.
# The Quality Manual, section 7, lets the Owner release a held version by a concession written into the hold, in public,
# with a reason. So the hold names this product & version, its status is RELEASED: CONCESSION, the reason is there, & it
# names a commit the record's last decision is about. A concession for an earlier delivery lets no later one out.
def concededHold(root, product, version, lastDecision):
  folder = os.path.join(root, 'RECORDS', 'HOLDS')
  if not os.path.isdir(folder):
    return None, ''
  trouble = ''
  for name in sorted(os.listdir(folder)):
    if not re.match(r'HOLD-\d{4}', name):
      continue
    with open(os.path.join(folder, name), 'r', encoding='utf-8', errors='replace') as handle:
      text = handle.read()
    held = field(text, 'Product') or ''
    if (field(text, 'Status') or '').upper() != 'RELEASED: CONCESSION' or product.lower() not in held.lower() or not namesVersion(held, version):
      continue
    reasons = [reason.strip() for reason in re.findall(r'^- \*\*By concession[^*\n]*\*\*[ \t]*(.*)$', text, re.MULTILINE)]
    reasons = [reason for reason in reasons if len(reason) >= MIN_ACCEPTANCE]
    if not reasons:
      trouble = name[:9] + ' says it is released by concession, & gives no reason.'
      continue
    commits = [commit for reason in reasons for commit in re.findall(r'`([0-9a-f]{7,40})`', reason)]
    if not any(commit[:7] in lastDecision for commit in commits):
      trouble = name[:9] + "'s concession names no commit the record's last decision is about."
      continue
    return name[:9], ''
  return None, trouble


# Check the release record. Return a list of problems, & the hold whose concession lets it out, or None.
def checkRecord(root, product, version):
  path = os.path.join(root, 'RECORDS', 'RELEASES', 'REL-' + product + '-v' + version + '.md')
  if not os.path.isfile(path):
    return ['No release record at RECORDS/RELEASES/REL-' + product + '-v' + version + '.md. Have the release inspected under WI-003 first.'], None
  with open(path, 'r', encoding='utf-8', errors='replace') as handle:
    text = handle.read()
  result = lastField(text, 'Result') or ''
  if result.upper().startswith('PASS'):
    return [], None
  conceded, trouble = None, ''
  if result.upper().startswith('HOLD'):
    conceded, trouble = concededHold(root, product, version, text[text.rindex('**Result:**'):])
  if conceded:
    return [], conceded
  return ['REL-' + product + '-v' + version + ' says "' + result + '", not PASS. Lift its hold by correction or by a written concession first.' + (' ' + trouble if trouble else '')], None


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
    if status.startswith('OPEN') and product.lower() in held.lower() and namesVersion(held, version):
      problems.append(name[:-3] + ' is open on ' + product + ' v' + version + '. A held release is not merged.')
  return problems


# Check the pull request description. Return a list of problems.
# A release that goes out by concession names the hold there, so nobody merges it as a plain PASS.
def checkBody(text, conceded):
  problems = []
  if conceded and conceded not in text:
    problems.append('This release goes out by the concession in ' + conceded + '. The description does not name it.')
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
  problems, conceded = checkRecord(root, product, version)
  problems += checkHolds(root, product, version)
  if body is not None:
    try:
      with open(body, 'r', encoding='utf-8', errors='replace') as handle:
        problems += checkBody(handle.read(), conceded)
    except OSError as error:
      print('Cannot read the pull request description: ' + str(error), file=sys.stderr)
      return 2
  for problem in problems:
    print('FAIL  ' + problem)
  if not problems:
    print('PASS  ' + product + ' v' + version + ' may be merged' + (", by the Owner's concession in " + conceded if conceded else '') + '.')
  return 1 if problems else 0


if __name__ == '__main__':
  sys.exit(main())
