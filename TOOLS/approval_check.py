#!/usr/bin/env python3
# Purple Team approval check.
# A dependency approval is written once, in REGISTERS/DEPENDENCIES, under SOP-008. The DEPENDENCY_APPROVALS.txt files
# a product ships carry copies of it, because the Engine reads them on the user's server. This tool holds the copies
# to the register, & writes them from it.
#
# Usage:
#   python3 TOOLS/approval_check.py                               Check the register itself.
#   python3 TOOLS/approval_check.py <Product> <tree>              Hold a product's records to the register.
#   python3 TOOLS/approval_check.py <Product> <tree> --fill       Write the register's approvals into its records.
#   python3 TOOLS/approval_check.py <Product> <tree> --facts <Dependency> [profile ...]
#                                                                 Print the facts an approval is given for.
#   python3 TOOLS/approval_check.py --index [folder of clones]    Write the register's index.
#
#   --register <folder>    Another register than this repository's, for the negative tests.
#
# Only --fill & --index write. An argument the tool does not know is refused, & nothing is written (NCR-0012).
#
# Exit 0: nothing to correct. A line that begins BEHIND, OUTSIDE or NOTE is information, & does not fail.
# Exit 1: something is wrong. Each line that begins FAIL says what.
# Exit 2: the tool could not run.
#
# What it cannot do: read an approval's conditions. It holds a product to the facts an approval was given for, which are
# the manifest's, the build's & the sandbox profile's. Whether a condition is still true is for a person to judge.

import collections
import datetime
import hashlib
import os
import re
import sys

PRODUCTS = ('HRProprietary', 'HRConvert2', 'HRCloud3', 'HRProtect')
STANDINGS = ('AUDITED', 'JUDGED', 'CARRIED', 'NOT RUN', 'OUTSIDE')
# The standings that owe a reader the evidence behind them.
NEEDS_A_REASON = ('JUDGED', 'OUTSIDE')
APPLICATION = 'Application'
APPLICATION_RECORD = os.path.join('Documentation', 'DEPENDENCY_APPROVALS.txt')
PIPELINES = os.path.join('Resources', 'Pipelines')
RECORD_NAME = 'DEPENDENCY_APPROVALS.txt'
# Pipelines a product keeps & does not offer. Neither the Engine nor canon's approvals tool reads their records.
PARKED = 'UNAPPROVED'
MANIFEST_HALVES = ('Resources/Engine/depends.php', 'Resources/Contract/depends.php')
APPROVAL_LINE = '  Approval record'
FACTS_LINE = '  Manifest facts, read from '
ANSWERS_LINE = '  Audit answers.'
UNAUDITED = 'NOT YET AUDITED'
# The facts a shipped record holds that an approval is given for. ABOUT_DEPENDENCIES.txt names them. A Purpose reworded is not one.
RECORD_FACTS = ('Binary', 'Programs', 'Install type', 'Package', 'Minimum version', 'License', 'Source')
# The manifest's keys that say how a dependency is built or fetched. A shipped record holds none of them.
BUILD_KEYS = ('BuildCommand', 'Fallback', 'ArchitectureOverrides', 'Architectures', 'VersionSource', 'Interpreter')
FACT_WIDTH = 46
INDEX_START = '<!-- approval_check.py --index writes from here -->'
INDEX_END = '<!-- to here -->'
# An approval given on or after this month & day expires on 1 January of the year after next. MN-0006.
SEASON_START = (11, 1)
WARN_DAYS = 60


# Return a file's text exactly as it is written.
def readText(path):
  with open(path, 'r', encoding='utf-8', newline='') as handle:
    return handle.read()


# Write text exactly as given.
def writeText(path, text):
  with open(path, 'w', encoding='utf-8', newline='') as handle:
    handle.write(text)


# Return the short SHA-256 this register names a text by.
def digest(text):
  return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


# Return a date written M/D/YYYY or YYYY-MM-DD, or None where it is neither.
def readDate(written):
  for form in ('%m/%d/%Y', '%Y-%m-%d'):
    try:
      return datetime.datetime.strptime(written.strip(), form).date()
    except ValueError:
      continue
  return None


# ----- A shipped record -----

# Return a record's lines, & where each dependency's section keeps its approval, its facts & its answers.
# A section canon's tool did not finish writing is left out, so nothing is ever written into one.
def readRecord(path):
  lines = readText(path).split('\n')
  sections = collections.OrderedDict()
  name, marks = None, {}
  for number, line in enumerate(lines):
    heading = re.match(r'^--(.+)--$', line)
    if heading and heading.group(1).strip('-'):
      name, marks = heading.group(1), {}
    elif name and line == APPROVAL_LINE:
      marks['approval'] = number
    elif name and line.startswith(FACTS_LINE):
      marks['facts'], marks['half'] = number, line[len(FACTS_LINE):].strip()
    elif name and line.startswith(ANSWERS_LINE):
      marks['answers'] = number
    elif name and line and not line.strip('-') and 'answers' in marks and 'approval' in marks and 'facts' in marks:
      marks['end'] = number
      sections[name], name = marks, None
  return lines, sections


# Return the approval a section holds, as the register keeps one: its approval block, a blank line & its answers.
def sectionText(lines, marks):
  approval = lines[marks['approval']:marks['facts']]
  while approval and not approval[-1].strip():
    approval.pop()
  return '\n'.join(approval + [''] + lines[marks['answers']:marks['end']])


# Return the value a text writes beside one label, on that label's own line.
def labelValue(text, label):
  found = re.search(r'^    ' + re.escape(label) + r'(?: +(.*))?$', text, re.MULTILINE)
  return (found.group(1) or '').strip() if found else ''


# Return every record a tree ships, as a dictionary of the record's name & its path. A parked pipeline's is left out.
def findRecords(tree):
  records = collections.OrderedDict()
  if os.path.isfile(os.path.join(tree, APPLICATION_RECORD)):
    records[APPLICATION] = os.path.join(tree, APPLICATION_RECORD)
  pipelineRoot = os.path.join(tree, PIPELINES)
  for folder in sorted(os.listdir(pipelineRoot)) if os.path.isdir(pipelineRoot) else []:
    path = os.path.join(pipelineRoot, folder, RECORD_NAME)
    if folder != PARKED and os.path.isfile(path):
      records[folder] = path
  return records


# ----- A product's code, read as text & never run -----

# Return the folders an application's files may be under. Canon keeps HRConvert2's half of its kit in Example/HRConvert2.
def applicationRoots(tree):
  return [root for root in (tree, os.path.join(tree, 'Example', 'HRConvert2')) if os.path.isdir(root)]


# Return where a quoted PHP string that opens at a position ends.
def endOfString(text, position):
  quote, position = text[position], position + 1
  while position < len(text) and text[position] != quote:
    position += 2 if text[position] == '\\' else 1
  return position + 1


# Return PHP text without its comments. A quoted string is kept whole, whatever it holds.
def withoutComments(text):
  kept, position = [], 0
  while position < len(text):
    if text[position] in '\'"':
      finish = endOfString(text, position)
      kept.append(text[position:finish])
      position = finish
    elif text.startswith('//', position) or text[position] == '#':
      finish = text.find('\n', position)
      position = len(text) if finish < 0 else finish
    elif text.startswith('/*', position):
      finish = text.find('*/', position)
      position = len(text) if finish < 0 else finish + 2
    else:
      kept.append(text[position])
      position += 1
  return ''.join(kept)


# Return the top level keys of a PHP array, each with its value as written. The position is just after the array's bracket.
def readArray(text, position):
  depth, begin, items = 1, position, []
  while position < len(text) and depth:
    character = text[position]
    if character in '\'"':
      position = endOfString(text, position)
      continue
    if character in '([':
      depth += 1
    elif character in ')]':
      depth -= 1
    if not depth or (character == ',' and depth == 1):
      items.append(text[begin:position])
      begin = position + 1
    position += 1
  pairs = collections.OrderedDict()
  for item in items:
    found = re.match(r"\s*'((?:[^'\\]|\\.)*)'\s*=>\s*(.*)\Z", item, re.DOTALL)
    if found:
      pairs[found.group(1)] = ' '.join(found.group(2).split())
  return pairs


# Return every entry of both halves of a tree's dependency manifest, by name. The Engine's half wins a name both hold.
def readManifest(tree):
  entries = {}
  for half in MANIFEST_HALVES:
    for root in applicationRoots(tree):
      path = os.path.join(root, half)
      if os.path.isfile(path):
        text = withoutComments(readText(path))
        for found in re.finditer(r"array\(\s*(?='Name'\s*=>)", text):
          entry = readArray(text, found.end())
          entries.setdefault(entry['Name'].strip("'"), entry)
        break
  return entries


# Return every sandbox profile a tree's application core declares, by name, each without the Reason it gives.
def readProfiles(tree):
  for root in applicationRoots(tree):
    for name in sorted(os.listdir(root)):
      if name.endswith('Core.php'):
        text = withoutComments(readText(os.path.join(root, name)))
        begin = text.find('function getSandboxProfiles')
        found = re.compile(r"\$SandboxProfiles\s*=\s*array\(\s*(?=')").search(text, begin) if begin >= 0 else None
        if found:
          reason = re.compile(r",?\s*'Reason'\s*=>\s*'(?:[^'\\]|\\.)*'(?:\.'(?:[^'\\]|\\.)*')*")
          return {profile: reason.sub('', value) for profile, value in readArray(text, found.end()).items()}
  return {}


# Return the build scripts & patches a build names, each with its digest. A script's own text is followed for more.
# A name in a script's comments builds nothing, so it is passed over.
def buildFiles(tree, text):
  folders = [os.path.join(root, 'Documentation', 'Build') for root in applicationRoots(tree)]
  shelf = {}
  for folder in reversed(folders):
    for place, _, names in os.walk(folder):
      if 'Tests' not in place.split(os.sep):
        shelf.update({name: os.path.join(place, name) for name in names if name.endswith(('.sh', '.py', '.patch', '.diff'))})
  found, waiting = {}, [text]
  while waiting:
    current = waiting.pop()
    for name in sorted(shelf):
      if name in current and name not in found:
        content = readText(shelf[name])
        found[name] = digest(content)
        waiting.append(re.sub(r'^\s*#.*$', '', content, flags=re.MULTILINE))
  return found


# Return how a manifest entry says a dependency is built or fetched, without the Purpose an override may give.
def buildText(entry):
  text = ' '.join(key + ' => ' + entry[key] for key in BUILD_KEYS if key in entry)
  return re.sub(r",?\s*'Purpose'\s*=>\s*'(?:[^'\\]|\\.)*'", '', text)


# Return the facts a tree gives for one dependency of one record, as far as the tree can say.
# A fact the tree does not hold is left out, so a fact not read is never taken for one that differs.
def readFacts(tree, manifest, profiles, lines, marks, dependency, profileNames):
  block = '\n'.join(lines[marks['facts']:marks['answers']])
  facts = collections.OrderedDict([('Manifest', marks['half'])])
  for label in RECORD_FACTS:
    facts[label] = labelValue(block, label) or '-'
  if dependency in manifest:
    entry = manifest[dependency]
    build = buildText(entry)
    files = buildFiles(tree, build)
    facts['Maximum version'] = entry.get('MaximumVersion', '').strip("'") or '-'
    facts['Build'] = digest(build) if build else '-'
    facts['Build files'] = ', '.join(name + ' ' + files[name] for name in sorted(files)) or '-'
  if profiles and profileNames:
    facts['Sandbox profile'] = ', '.join(name + ' ' + (digest(profiles[name]) if name in profiles else 'none') for name in profileNames)
  return facts


# ----- The register -----

# Return the rows of the first table in a text, each a dictionary by column heading.
def readTable(text):
  rows = [[cell.strip() for cell in line.strip().strip('|').split('|')] for line in text.split('\n') if line.startswith('|')]
  return [dict(zip(rows[0], row)) for row in rows[2:]] if len(rows) > 2 else []


# Return the facts a cell or a block writes, as a dictionary. A cell parts them with semicolons & a block with lines.
def readWrittenFacts(cell):
  facts = collections.OrderedDict()
  for part in cell.split('; ') if cell not in ('', '-', '–') else []:
    label, _, value = part.partition(': ')
    facts[label.strip().strip('`')] = value.strip().strip('`')
  return facts


# Return one approval of a register file, from the text beneath its heading.
def readApproval(number, body):
  blocks = re.findall(r'^```text\n(.*?)\n```$', body, re.DOTALL | re.MULTILINE)
  facts, label = collections.OrderedDict(), ''
  for line in blocks[0].split('\n')[1:] if blocks else []:
    label = line[4:FACT_WIDTH + 4].strip() or label
    value = line[FACT_WIDTH + 4:].strip()
    facts[label] = facts[label] + ', ' + value if label in facts else value
  text = blocks[1] if len(blocks) > 1 else ''
  rows = readTable(body.split('```')[0])
  for row in rows:
    row['Records'] = [record.strip() for record in row.get('Records', '').split(',') if record.strip()]
    row['Own'] = readWrittenFacts(row.get('Facts of its own', ''))
  return {'Number': number, 'Facts': facts, 'Text': text, 'Digest': digest(text), 'Rows': rows}


# Return the register: each dependency's file, approvals & history, & the dependencies listed as not yet audited.
def readRegister(folder):
  register, waiting = collections.OrderedDict(), []
  for name in sorted(os.listdir(folder), key=str.lower):
    path = os.path.join(folder, name)
    if name == 'README.md':
      section = readText(path).partition('## Not yet audited')[2]
      waiting = [row['Dependency'] for row in readTable(section)]
    if not (name.startswith('DR-') and name.endswith('.md')):
      continue
    text = readText(path)
    field = re.search(r'^\*\*Dependency:\*\* (.+)$', text, re.MULTILINE)
    parts = re.split(r'^## (.+)$', text, flags=re.MULTILINE)
    bodies = dict(zip(parts[1::2], parts[2::2]))
    approvals = [readApproval(int(title.split()[1]), body) for title, body in bodies.items() if re.match(r'^Approval \d+$', title)]
    register[field.group(1).strip() if field else name] = {'File': name, 'Text': text, 'Approvals': approvals,
                                                          'History': readTable(bodies.get('History', ''))}
  return register, waiting


# Return the approval & the row that cover one section of one product, or a pair of None.
def findCover(register, product, record, dependency):
  for approval in register.get(dependency, {'Approvals': []})['Approvals']:
    for row in approval['Rows']:
      if row.get('Product') == product and record in row['Records']:
        return approval, row
  return None, None


# ----- Checking the register itself -----

# Return the latest day an approval given on a day may expire on, by MN-0006.
def latestExpiry(approved):
  return datetime.date(approved.year + (2 if (approved.month, approved.day) >= SEASON_START else 1), 1, 1)


# Return what is wrong with an approval's own words & dates.
def judgeText(text):
  problems = []
  status, approvedOn, expiresOn = (labelValue(text, label) for label in ('Status', 'Approved on', 'Expires on'))
  if not text.startswith(APPROVAL_LINE + '\n') or ANSWERS_LINE not in text:
    return ['its approval block is missing or is not laid out as a record writes one']
  if status not in ('ADOPTED', 'OWNED'):
    problems.append('its Status is "' + status + '", & only ADOPTED or OWNED approves')
  approved, expires = readDate(approvedOn), readDate(expiresOn)
  if approved is None:
    problems.append('its Approved on is "' + approvedOn + '", which is not a date')
  if status == 'OWNED' and expiresOn.startswith('NOT APPLICABLE'):
    return problems
  if expires is None:
    problems.append('its Expires on is "' + expiresOn + '", which is not a date')
  elif (expires.month, expires.day) != (1, 1) or (approved and not approved < expires <= latestExpiry(approved)):
    problems.append('it expires on ' + expiresOn + '. An approval expires on a 1 January, no later than '
                    + (latestExpiry(approved).strftime('%m/%d/%Y') if approved else 'MN-0006 allows'))
  return problems


# Return what is wrong with an approval's rows. The covered dictionary holds every section already claimed by another.
def judgeRows(dependency, approval, covered):
  problems = []
  if not approval['Rows']:
    problems.append('it covers nothing. Name the products & records it was given for')
  for row in approval['Rows']:
    product, standing = row.get('Product', ''), row.get('Standing', '')
    if product not in PRODUCTS:
      problems.append('it names the product "' + product + '", which is none of ' + ', '.join(PRODUCTS))
    if standing not in STANDINGS:
      problems.append('its row for ' + product + ' has the standing "' + standing + '", which is none of ' + ', '.join(STANDINGS))
    if standing in NEEDS_A_REASON and row.get('How it was judged', '') in ('', '-', '–'):
      problems.append('its row for ' + product + ' is ' + standing + ' & does not say how it was judged')
    for record in row['Records']:
      key = (product, record, dependency)
      if key in covered:
        problems.append('it covers ' + record + ' in ' + product + ', which approval ' + str(covered[key]) + ' already covers')
      covered[key] = approval['Number']
  return problems


# Return what is wrong between a file's approvals & its history. Numbers are never reused, & a text is never changed quietly.
def judgeHistory(entry):
  problems, history = [], {row.get('Approval'): row for row in entry['History']}
  if len(history) != len(entry['History']):
    problems.append('its History uses a number twice')
  for approval in entry['Approvals']:
    row = history.pop(str(approval['Number']), None)
    if row is None:
      problems.append('approval ' + str(approval['Number']) + ' has no line in its History')
      continue
    if row.get('Text', '').strip('`') != approval['Digest']:
      problems.append('approval ' + str(approval['Number']) + ' reads ' + approval['Digest'] + ' & its History says ' + row.get('Text', '')
                      + '. A new text is a new approval, with the next number')
    for label in ('Approved on', 'Expires on'):
      if row.get(label) != labelValue(approval['Text'], label):
        problems.append('approval ' + str(approval['Number']) + ' & its History give a different ' + label)
    if row.get('State') != 'CURRENT':
      problems.append('approval ' + str(approval['Number']) + ' is still written out, & its History calls it ' + row.get('State', ''))
  problems += ['its History calls approval ' + number + ' CURRENT, & the file does not hold it' for number, row in history.items() if row.get('State') == 'CURRENT']
  return problems


# Check the register itself, & return how many things are wrong.
def checkRegister(folder, today):
  register, waiting = readRegister(folder)
  failures, covered, approvals = 0, {}, 0
  for dependency, entry in register.items():
    problems = [] if entry['File'] == fileName(dependency) else ['it is for ' + dependency + ', so its name should be ' + fileName(dependency)]
    if '**ID:** ' + entry['File'][:-3] + '\n' not in entry['Text']:
      problems.append('its ID is not its name')
    if dependency in waiting:
      problems.append('it is approved, & the index still lists it as not yet audited')
    problems += judgeHistory(entry)
    for approval in entry['Approvals']:
      approvals += 1
      label = 'approval ' + str(approval['Number']) + ': '
      problems += [label + problem for problem in judgeText(approval['Text']) + judgeRows(dependency, approval, covered)]
      expires = readDate(labelValue(approval['Text'], 'Expires on'))
      if expires and (expires - today).days <= WARN_DAYS:
        print('NOTE  ' + entry['File'] + '  Approval ' + str(approval['Number']) + (' lapsed after ' if expires < today else ' lapses after ') + expires.isoformat() + '.')
    for problem in problems:
      print('FAIL  ' + entry['File'] + '  ' + problem[0].upper() + problem[1:] + '.')
    failures += len(problems)
  if readIndex(folder) != approvedTable(register):
    print('FAIL  README.md  Its index is not the register\'s. Run: python3 TOOLS/approval_check.py --index')
    failures += 1
  print(str(len(register)) + ' dependencies, ' + str(approvals) + ' approval(s), ' + str(len(covered)) + ' section(s) covered, '
        + str(len(waiting)) + ' not yet audited, ' + str(failures) + ' failure(s).')
  return failures


# ----- Holding a product to the register -----

# Return each fact a product gives that is not the one its approval was given for, & the names of those the tree could not say.
def compareFacts(approval, row, actual):
  expected = collections.OrderedDict(approval['Facts'])
  expected.update(row['Own'])
  differ = []
  for label, value in expected.items():
    if label in actual and actual[label] != value:
      now, given = actual[label].split(', '), value.split(', ')
      differ.append('its ' + label + ' is "' + (', '.join(part for part in now if part not in given) or '-')
                    + '", & the approval was given for "' + (', '.join(part for part in given if part not in now) or '-') + '"')
  return differ, [label for label in expected if label not in actual]


# Return a section's result & what to say of it. The result is OK, OPEN, BEHIND, OUTSIDE or FAIL.
def judgeSection(register, waiting, product, record, dependency, held, today):
  approval, row = findCover(register, product, record, dependency)
  approved = labelValue(held, 'Status') not in ('', UNAUDITED)
  if approval is None:
    if approved:
      return 'FAIL', 'Is approved here, & the register covers it with no approval. Add its scope to the register, or take the approval out.'
    if dependency not in waiting and dependency not in register:
      return 'FAIL', 'Is in no list of the register. Add it to *Not yet audited* with --index, or audit it.'
    return 'OPEN', ''
  if row['Standing'] == 'OUTSIDE':
    return ('OUTSIDE', row.get('How it was judged', '')) if approved else ('OPEN', '')
  if digest(held) == approval['Digest']:
    return 'OK', ''
  for past in register[dependency]['History']:
    if past.get('Text', '').strip('`') == digest(held) and past.get('State') != 'CURRENT':
      expires = readDate(past.get('Expires on', ''))
      if expires and expires >= today:
        return 'BEHIND', 'Holds approval ' + past['Approval'] + ', in date to ' + past['Expires on'] + '. The register is at ' + str(approval['Number']) + '.'
  return 'FAIL', ('Is not approved here, & the register covers it' if not approved else 'Reads as no approval the register has given') + '. Run --fill.'


# Return a record's lines with one section's approval & answers replaced by the register's.
def fillSection(lines, marks, text):
  approval, _, answers = text.partition('\n\n')
  return (lines[:marks['approval']] + approval.split('\n') + [''] + lines[marks['facts']:marks['answers']]
          + answers.split('\n') + lines[marks['end']:])


# Fill one record from the register, & return how many sections changed. A section whose facts differ is left as it is.
def fillRecord(register, product, record, path, factsOf):
  changed = 0
  for dependency in readRecord(path)[1]:
    lines, sections = readRecord(path)
    approval, row = findCover(register, product, record, dependency)
    if approval is None or row['Standing'] == 'OUTSIDE' or digest(sectionText(lines, sections[dependency])) == approval['Digest']:
      continue
    if row['Standing'] != 'NOT RUN' and compareFacts(approval, row, factsOf(lines, sections[dependency], dependency, approval))[0]:
      continue
    writeText(path, '\n'.join(fillSection(lines, sections[dependency], approval['Text'])))
    changed += 1
  return changed


# Hold a product's records to the register, filling them first where asked, & return how many things are wrong.
def checkProduct(folder, product, tree, fill, today):
  register, waiting = readRegister(folder)
  records, manifest, profiles = findRecords(tree), readManifest(tree), readProfiles(tree)
  factsOf = lambda lines, marks, dependency, approval: readFacts(tree, manifest, profiles, lines, marks, dependency, profileNames(approval))
  counts, unread, seen = collections.Counter(), set(), set()
  if fill:
    print('Filled ' + str(sum(fillRecord(register, product, record, path, factsOf) for record, path in records.items())) + ' section(s).')
  for record, path in records.items():
    lines, sections = readRecord(path)
    for dependency, marks in sections.items():
      seen.add((record, dependency))
      result, reason = judgeSection(register, waiting, product, record, dependency, sectionText(lines, marks), today)
      approval, row = findCover(register, product, record, dependency)
      if approval and row['Standing'] not in ('NOT RUN', 'OUTSIDE'):
        differ, missing = compareFacts(approval, row, factsOf(lines, marks, dependency, approval))
        unread.update(dependency + ' (' + label + ')' for label in missing)
        if differ:
          result, reason = 'FAIL', 'Is outside its approval: ' + '; '.join(differ) + '. Audit it again, or record in the register why it holds.'
      counts[result] += 1
      if reason:
        print(result.ljust(7) + ' ' + record + ' :: ' + dependency + '  ' + reason)
  for line in staleScope(register, product, records, seen) + (['NOTE    This tree does not say: ' + ', '.join(sorted(unread)) + '.'] if unread else []):
    print(line)
  print(product + ': ' + str(len(records)) + ' record(s), ' + ', '.join(str(counts[result]) + ' ' + result for result in ('OK', 'BEHIND', 'OUTSIDE', 'OPEN', 'FAIL')) + '.')
  return counts['FAIL']


# Return the sandbox profiles an approval names among its facts.
def profileNames(approval):
  written = approval['Facts'].get('Sandbox profile', '-')
  return [part.split()[0] for part in written.split(', ')] if written not in ('', '-') else []


# Return a line for each section the register covers in a product that the tree does not hold.
def staleScope(register, product, records, seen):
  return ['NOTE    ' + record + ' :: ' + dependency + '  Is covered by the register, & this tree does not name it.'
          for dependency, entry in register.items() for approval in entry['Approvals'] for row in approval['Rows']
          if row.get('Product') == product for record in row['Records'] if (record, dependency) not in seen]


# Print the facts of one dependency, as a register file writes them, & return how many records gave a different answer.
def showFacts(product, tree, dependency, names):
  manifest, profiles, answers = readManifest(tree), readProfiles(tree), collections.OrderedDict()
  for record, path in findRecords(tree).items():
    lines, sections = readRecord(path)
    if dependency in sections:
      facts = readFacts(tree, manifest, profiles, lines, sections[dependency], dependency, names)
      answers.setdefault(renderFacts(facts), []).append(record)
  for text, records in answers.items():
    print(product + ': ' + ', '.join(records) + '\n' + text + '\n')
  if not answers:
    print('No record of ' + product + ' names ' + dependency + '.', file=sys.stderr)
  return 0 if answers else 2


# Return a dictionary of facts laid out as a register file writes them. Each build file has a line of its own.
def renderFacts(facts):
  lines = ['  Facts this approval was given for']
  for label, value in facts.items():
    parts = value.split(', ') if label == 'Build files' else [value]
    lines += ['    ' + (label if part is parts[0] else '').ljust(FACT_WIDTH) + part for part in parts]
  return '\n'.join(lines)


# ----- The index -----

# Return the name of a dependency's register file.
def fileName(dependency):
  return 'DR-' + dependency.replace(' ', '-') + '.md'


# Return the index of what is approved: a line for each approval, with its standing in each product.
def approvedTable(register):
  table = ['| Dependency | Approval | Expires on | ' + ' | '.join(PRODUCTS) + ' |', '| :--- | :---: | :--- |' + ' :--- |' * len(PRODUCTS)]
  for dependency, entry in register.items():
    for approval in entry['Approvals']:
      cells = []
      for product in PRODUCTS:
        rows = [row for row in approval['Rows'] if row.get('Product') == product]
        cells.append(', '.join(row['Standing'] + ' ' + str(len(row['Records'])) for row in rows) or '–')
      table.append('| [' + dependency + '](' + entry['File'] + ') | ' + str(approval['Number']) + ' | ' + labelValue(approval['Text'], 'Expires on') + ' | ' + ' | '.join(cells) + ' |')
  return '\n'.join(table)


# Return the index of what is not yet audited, from the products' own records: how many of each product's name each dependency.
def waitingTable(register, cloneRoot):
  named = collections.defaultdict(collections.Counter)
  for product in PRODUCTS:
    for path in findRecords(os.path.join(cloneRoot, product)).values():
      for dependency in readRecord(path)[1]:
        if dependency not in register:
          named[dependency][product] += 1
  table = ['| Dependency | ' + ' | '.join(PRODUCTS) + ' |', '| :--- |' + ' :---: |' * len(PRODUCTS)]
  return '\n'.join(table + ['| ' + dependency + ' | ' + ' | '.join(str(named[dependency][product] or '–') for product in PRODUCTS) + ' |'
                            for dependency in sorted(named, key=str.lower)])


# Return the index of what is approved, as the register's README holds it now.
def readIndex(folder):
  path = os.path.join(folder, 'README.md')
  text = readText(path) if os.path.isfile(path) else ''
  return text.partition(INDEX_START + '\n')[2].partition('\n' + INDEX_END)[0]


# Write the index, & the list of what is not yet audited where a folder of clones is given. Return an exit status.
def writeIndex(folder, cloneRoot):
  path = os.path.join(folder, 'README.md')
  text, register = readText(path), readRegister(folder)[0]
  if INDEX_START not in text or INDEX_END not in text:
    print('README.md has no place for the index. It is written between "' + INDEX_START + '" & "' + INDEX_END + '".', file=sys.stderr)
    return 2
  before, _, rest = text.partition(INDEX_START + '\n')
  text = before + INDEX_START + '\n' + approvedTable(register) + '\n' + INDEX_END + rest.partition(INDEX_END)[2]
  if cloneRoot:
    missing = [product for product in PRODUCTS if not os.path.isdir(os.path.join(cloneRoot, product))]
    if missing:
      print('These clones are not in ' + cloneRoot + ': ' + ', '.join(missing), file=sys.stderr)
      return 2
    head, heading, tail = text.partition('## Not yet audited\n')
    text = head + heading + re.sub(r'^\|.*\|$(\n\|.*\|$)*', lambda _: waitingTable(register, cloneRoot), tail, count=1, flags=re.MULTILINE)
  writeText(path, text)
  print('Wrote the index of ' + str(len(register)) + ' dependencies.')
  return 0


# ----- The command line -----

# Print how the tool is used, with the reason it did not run, & return the exit status of a tool that could not run.
def refuse(reason):
  print(reason + ' Nothing was written.\nUsage: python3 TOOLS/approval_check.py [<Product> <tree> [--fill | --facts <Dependency> [profile ...]] | --index [clones]] [--register <folder>]', file=sys.stderr)
  return 2


def main():
  arguments = sys.argv[1:]
  folder = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'REGISTERS', 'DEPENDENCIES')
  if '--register' in arguments:
    place = arguments.index('--register')
    if place + 1 >= len(arguments):
      return refuse('--register names no folder.')
    folder = arguments[place + 1]
    del arguments[place:place + 2]
  if not os.path.isdir(folder):
    return refuse('There is no register at ' + folder + '.')
  if not arguments:
    return 1 if checkRegister(folder, datetime.date.today()) else 0
  if arguments[0] == '--index' and len(arguments) <= 2:
    return writeIndex(folder, arguments[1] if len(arguments) == 2 else None)
  if arguments[0] not in PRODUCTS or len(arguments) < 2:
    return refuse('"' + ' '.join(arguments) + '" is not a use of this tool.')
  product, tree, rest = arguments[0], arguments[1], arguments[2:]
  if not findRecords(tree):
    return refuse(tree + ' holds no dependency approval record.')
  if rest in ([], ['--fill']):
    return 1 if checkProduct(folder, product, tree, bool(rest), datetime.date.today()) else 0
  if rest[0] == '--facts' and len(rest) > 1:
    return showFacts(product, tree, rest[1], rest[2:])
  return refuse('"' + ' '.join(rest) + '" is not a use of this tool.')


if __name__ == '__main__':
  sys.exit(main())
