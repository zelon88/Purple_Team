#!/usr/bin/env python3
# Purple Team drift check.
# Compares the QC tools that every Engine application carries against the canon copy,
# and compares documents that one repository keeps in two places.
# It reads only. It changes nothing.
#
# It also checks that the relative links in named documents lead to files that exist, & that a
# document GitHub renders outside the file tree, such as .github/SECURITY.md, uses only links
# that still work there.
#
# Usage:  python3 TOOLS/drift_check.py <folder holding the repository clones> [manifest]
#
# Exit 0: no undeclared drift.
# Exit 1: undeclared drift, a missing shared file, a mirror pair that differs, or a broken link.
# A copy canon has had & has since changed is reported as BEHIND & fails nothing. That needs canon's clone with its history:
# from a shallow one it cannot be told from a changed copy, & fails.
# Exit 2: the manifest or the clone folder could not be read.
#
# A copy that differs from canon but carries an "ur" Engine stamp (for example v5.0.0ur)
# as its own stamp is reported as UNRECONCILED. That is declared, expected drift & does not
# fail the check. A file's own stamp is the first line of its header that holds a version alone,
# such as "// / v5.1.2ur." or "v5.0.1ur.", or a version variable, such as $EngineVersion = 'v5.1.2ur';.
# A stamp mentioned in the text, such as "as v4.3.1ur", declares nothing (NCR-0024).

import hashlib
import os
import re
import subprocess
import sys

LINK = re.compile(r'\]\(([^)\s]+)\)')
BLOB = re.compile(r'^https://github\.com/([^/]+)/([^/]+)/blob/([^/]+)/([^#?]+)')

HEADER_STAMP = re.compile(r'^\s*(?:(?://|#|\*)\s*/?\s*)?v\d+\.\d+\.\d+(ur|r)?\.?\s*$')
VERSION_VARIABLE = re.compile(r'^\s*\$?[A-Za-z_]*[Vv]ersion\s*=\s*[\'"]v\d+\.\d+\.\d+ur[\'"]')
HEADER_LINES = 40


# Return the sha256 of a file, or None when it cannot be read.
def fileHash(filePath):
  try:
    with open(filePath, 'rb') as handle:
      return hashlib.sha256(handle.read()).hexdigest()
  except OSError:
    return None


# Return git's name for a file's content, or None when it cannot be read.
def gitBlob(filePath):
  try:
    with open(filePath, 'rb') as handle:
      data = handle.read()
  except OSError:
    return None
  return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


# Return git's name for every version of a file canon has had, newest first. Empty where canon's clone has no history.
def canonVersions(canonRoot, relPath):
  try:
    result = subprocess.run(['git', '-C', canonRoot, 'log', '--format=', '--raw', '--no-abbrev', '--no-renames', 'HEAD', '--', relPath],
      capture_output=True, text=True, check=False)
  except OSError:
    return []
  return [line.split()[3] for line in result.stdout.splitlines() if line.startswith(':') and set(line.split()[3]) != {'0'}]


# Return True when the file's own stamp is an "ur" stamp: its header's version line, or a version variable.
def carriesUrStamp(filePath):
  try:
    with open(filePath, 'r', encoding='utf-8', errors='replace') as handle:
      lines = handle.read().splitlines()
  except OSError:
    return False
  for line in lines[:HEADER_LINES]:
    match = HEADER_STAMP.match(line)
    if match:
      return match.group(1) == 'ur'
  for line in lines:
    if VERSION_VARIABLE.match(line):
      return True
  return False


# Parse the manifest. Return (canon, repos, shared, mirrors, links, policies, also), or None with a message on stderr.
def readManifest(manifestPath):
  canon, repos, shared, mirrors, links, policies, also = None, [], [], [], [], [], []
  try:
    with open(manifestPath, 'r', encoding='utf-8') as handle:
      lines = handle.readlines()
  except OSError as error:
    print('Cannot read the manifest: ' + str(error), file=sys.stderr)
    return None
  for number, line in enumerate(lines, 1):
    words = line.split('#', 1)[0].split()
    if not words:
      continue
    kind, values = words[0], words[1:]
    if kind == 'canon' and len(values) == 1:
      canon = values[0]
    elif kind == 'repos' and values:
      repos.extend(values)
    elif kind == 'shared' and (len(values) == 1 or (len(values) == 3 and values[1] == 'was')):
      shared.append((values[0], values[2] if len(values) == 3 else None))
    elif kind == 'mirror' and len(values) == 2:
      mirrors.append((values[0], values[1]))
    elif kind == 'links' and len(values) == 1:
      links.append(values[0])
    elif kind == 'policy' and len(values) == 1:
      policies.append(values[0])
    elif kind == 'also' and values:
      also.extend(values)
    else:
      print('Manifest line ' + str(number) + ' is not understood: ' + line.strip(), file=sys.stderr)
      return None
  if canon is None or canon not in repos:
    print('The manifest must name a canon repository that is also listed under repos.', file=sys.stderr)
    return None
  return canon, repos, shared, mirrors, links, policies, also


# Check every shared file against canon. Return the number of failures.
# A copy canon has had, & has since changed, is behind & not drift: the product takes canon's at its next sync. A file canon
# has renamed is read under its old name until then.
def checkShared(cloneRoot, canon, repos, shared):
  failures = 0
  for relPath, oldPath in shared:
    canonHash = fileHash(os.path.join(cloneRoot, canon, relPath))
    if canonHash is None:
      print('FAIL     ' + canon + '/' + relPath + '  Canon copy is missing. Restore it in canon first.')
      failures += 1
      continue
    for repo in repos:
      if repo == canon:
        continue
      heldPath = relPath
      if oldPath and not os.path.isfile(os.path.join(cloneRoot, repo, relPath)):
        heldPath = oldPath
      copyPath = os.path.join(cloneRoot, repo, heldPath)
      copyHash = fileHash(copyPath)
      if copyHash is None:
        print('FAIL     ' + repo + '/' + relPath + '  Missing. Copy it from ' + canon + '.')
        failures += 1
      elif copyHash == canonHash:
        print('OK       ' + repo + '/' + heldPath)
      elif carriesUrStamp(copyPath):
        print('UNRECON  ' + repo + '/' + heldPath + '  Differs from canon & carries an ur stamp. Reconcile in ' + canon + '.')
      elif gitBlob(copyPath) in canonVersions(os.path.join(cloneRoot, canon), heldPath):
        print('BEHIND   ' + repo + '/' + heldPath + '  An older copy of canon\'s, unchanged. It takes canon\'s at its next sync.')
      else:
        print('FAIL     ' + repo + '/' + heldPath + '  Differs from canon with no ur stamp. Reconcile it or stamp it ur.')
        failures += 1
  return failures


# Check every mirror pair inside each repository. Return the number of failures.
def checkMirrors(cloneRoot, repos, mirrors):
  failures = 0
  for repo in repos:
    for first, second in mirrors:
      firstHash = fileHash(os.path.join(cloneRoot, repo, first))
      secondHash = fileHash(os.path.join(cloneRoot, repo, second))
      if firstHash is None and secondHash is None:
        continue
      if firstHash is None or secondHash is None:
        print('NOTE     ' + repo + '  Carries only one of ' + first + ' & ' + second + '.')
      elif firstHash != secondHash:
        print('FAIL     ' + repo + '  ' + first + ' & ' + second + ' differ. Keep one source & copy it to the other.')
        failures += 1
      else:
        print('OK       ' + repo + '  ' + first + ' = ' + second)
  return failures


# Check that every relative link in each named document resolves. Return the number of failures.
def checkLinks(cloneRoot, repos, links):
  failures = 0
  for repo in repos:
    for relPath in links:
      docPath = os.path.join(cloneRoot, repo, relPath)
      try:
        with open(docPath, 'r', encoding='utf-8', errors='replace') as handle:
          text = handle.read()
      except OSError:
        continue
      for target in LINK.findall(text):
        if re.match(r'^[a-z]+:', target) or target.startswith('#'):
          continue
        targetPath = os.path.normpath(os.path.join(os.path.dirname(docPath), target.split('#', 1)[0]))
        if os.path.exists(targetPath):
          print('OK       ' + repo + '/' + relPath + '  -> ' + target)
        else:
          print('FAIL     ' + repo + '/' + relPath + '  Links to ' + target + ', which does not exist. Add the file or fix the link.')
          failures += 1
  return failures


# Check a document GitHub renders outside the file tree, as it renders .github/SECURITY.md at
# /security/policy. A relative link there resolves against that address & lands on a 404, even
# when the file exists. Every link must be absolute. A link into the same repository's files must
# use the HEAD ref, so it follows the default branch whatever its name, & must lead to a file
# that exists. Return the number of failures.
def checkPolicies(cloneRoot, repos, policies):
  failures = 0
  for repo in repos:
    for relPath in policies:
      docPath = os.path.join(cloneRoot, repo, relPath)
      try:
        with open(docPath, 'r', encoding='utf-8', errors='replace') as handle:
          text = handle.read()
      except OSError:
        print('FAIL     ' + repo + '/' + relPath + '  Missing. Every repository needs it.')
        failures += 1
        continue
      for target in LINK.findall(text):
        if target.startswith('#'):
          continue
        if not re.match(r'^https?://', target):
          print('FAIL     ' + repo + '/' + relPath + '  Relative link ' + target + ' breaks where GitHub renders this file. Use https://github.com/<owner>/' + repo + '/blob/HEAD/<path>.')
          failures += 1
          continue
        blob = BLOB.match(target)
        if blob is None or blob.group(2).lower() != repo.lower():
          print('OK       ' + repo + '/' + relPath + '  -> ' + target)
          continue
        if blob.group(3) != 'HEAD':
          print('FAIL     ' + repo + '/' + relPath + '  Link pins the ref ' + blob.group(3) + '. Use HEAD, which follows the default branch.')
          failures += 1
        elif os.path.exists(os.path.join(cloneRoot, repo, blob.group(4))):
          print('OK       ' + repo + '/' + relPath + '  -> ' + target)
        else:
          print('FAIL     ' + repo + '/' + relPath + '  Links to ' + blob.group(4) + ', which does not exist. Add the file or fix the link.')
          failures += 1
  return failures


def main():
  if len(sys.argv) not in (2, 3):
    print('Usage: python3 TOOLS/drift_check.py <folder holding the repository clones> [manifest]', file=sys.stderr)
    return 2
  cloneRoot = sys.argv[1]
  manifestPath = sys.argv[2] if len(sys.argv) == 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'drift_manifest.txt')
  manifest = readManifest(manifestPath)
  if manifest is None:
    return 2
  canon, repos, shared, mirrors, links, policies, also = manifest
  missing = [repo for repo in repos + also if not os.path.isdir(os.path.join(cloneRoot, repo))]
  if missing:
    print('These clones are not in ' + cloneRoot + ': ' + ', '.join(missing), file=sys.stderr)
    return 2
  failures = checkShared(cloneRoot, canon, repos, shared) + checkMirrors(cloneRoot, repos, mirrors) + checkLinks(cloneRoot, repos, links) + checkPolicies(cloneRoot, repos + also, policies)
  print('')
  print(str(failures) + ' failure(s).')
  return 1 if failures else 0


if __name__ == '__main__':
  sys.exit(main())
