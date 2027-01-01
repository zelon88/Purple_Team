#!/usr/bin/env python3
"""A candidate's long runs, split across GitHub's machines: every round of every suite & every planted fault, T-PURPLE-013.

Usage:
    runs.py plan <tree> [--rounds=10] [--parts=20] [--costs=FILE] [--only=NAME,NAME]
        Print the parts as JSON: every suite the tree's runner runs, for every round, & every fault both planters declare for the
        tree, in parts of about the same length by the costs given, in seconds. What cannot run in a part is listed as left.
        --only plans the suites & faults named alone, such as what failed on the candidate before, SOP-009 The catalog.
    runs.py part <tree> <image> <part.json> <logs>
        As root, with the image loaded: run one part in a new machine made from the image, with the tree at /srv/tree, & write
        what each command printed, & status.json, into <logs>, a folder that must not exist yet.
    runs.py gather <plan.json> <folder>
        Read every part's logs, each in a folder of <folder> named by the part, & write summary.txt & costs.json there.

A part runs the product's own commands, as its Tester would: its suite runner with --rounds & the suites named, & each planter
with --only. So a round of a suite is run as the runner runs it, & a fault is planted & judged as the planter does it.
A machine is made from a release's image, with the tools that release installs by its documents, & the tree is put in it.
Nothing is left out in silence: gather names each suite that did not run every round it was planned for, & each fault that no
planter reported, as a failure, & a part with no logs as MISSING. NCR-0091.
Exit 0: every part ran, & everything it was given passed or was caught. 1: something failed, or is missing. 2: it could not start.
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CELL = os.path.join(HERE, 'cell.sh')
TESTS = 'Documentation/Build/Tests'
# Each product's suite runner, its suites that the runner leaves out, & its planters: a name, the planter & its list.
PRODUCTS = {
    'convertCore.php': ('HRConvert2', 'Documentation/Build/hrconvert2-run-suites.sh', 'hrconvert2-test-', ('test_starter', 'test_quarantine'),
                        (('faults', 'Documentation/Build/hrconvert2-plant-faults.py', 'Documentation/Build/hrconvert2-faults.txt'),
                         ('engine', 'Documentation/Build/engine-plant-faults.py', 'Documentation/Build/engine-faults.txt'))),
}
SUITE_LINE = re.compile(r'^(PASS|FAIL|BUSY)\s+(\S+)\s+exit (\d+) in (\d+) s', re.M)
FAULT_LINE = re.compile(r'^(CAUGHT|MISSED|NO PASS|REFUSED|SKIPPED)\s+([A-Z]\d+)\b(.*)$', re.M)
SECONDS = re.compile(r'in (\d+) s')
# Seconds a fault takes where no run has measured it yet, by its planter. A suite's round is given 60.
DEFAULT = {'faults': 90, 'engine': 30}


# Say why it cannot go on, & stop with 2.
def stop(words):
    print(f'runs: {words}', file=sys.stderr)
    sys.exit(2)


# The product whose tree this is, by its core's file, or a stop.
def product_of(tree):
    for core, product in PRODUCTS.items():
        if os.path.isfile(os.path.join(tree, core)):
            return product
    stop(f'{tree} is no tree of a product this knows: ' + ', '.join(product[0] for product in PRODUCTS.values()) + '.')


# The faults a list declares, each with its fields, in order.
def faults_in(path):
    faults = []
    with open(path, encoding='utf-8', errors='replace') as handle:
        for block in re.split(r'\n(?=FAULT )', handle.read()):
            found = re.match(r'FAULT (\S+)\n', block)
            if found:
                faults.append((found.group(1), dict(re.findall(r'^(\w+): ?(.*)$', block, re.M))))
    return faults


# Every unit of work of a tree: each suite with the rounds it runs, & each fault, with what is left & why.
def work_of(tree, rounds):
    name, runner, own, left_out, planters = product_of(tree)
    suites = sorted(file.removesuffix('-cli.php') for file in os.listdir(os.path.join(tree, TESTS)) if re.match(r'test_\w+-cli\.php$', file))
    present = set(suites)
    engine = [(suite, rounds) for suite in suites if suite not in left_out]
    mine = [(file.removesuffix('-cli.php'), 1) for file in sorted(os.listdir(os.path.join(tree, 'Documentation/Build'))) if file.startswith(own) and file.endswith('-cli.php')]
    faults, left = [], [{'what': suite, 'why': 'the runner leaves it out'} for suite in left_out if suite in present]
    for planter, _, declared in planters:
        for fault, fields in faults_in(os.path.join(tree, declared)):
            where, suite = fields.get('Where', 'tree').strip() or 'tree', fields.get('Suite', '').strip()
            if where != 'tree':
                left.append({'what': fault, 'why': f'planted in an installation, {where}'})
            elif suite and suite.startswith('test_') and suite not in present:
                left.append({'what': fault, 'why': f'its suite, {suite}, is not in this tree'})
            elif suite in left_out:
                left.append({'what': fault, 'why': f'its suite, {suite}, is one the runner leaves out'})
            else:
                faults.append((planter, fault))
    return name, runner, engine + mine, faults, left


# The parts: units split so that a suite's rounds may go to several parts, each part about as long as the others.
def plan(tree, rounds, count, costs, only=None):
    name, runner, suites, faults, left = work_of(tree, rounds)
    if only:
        unknown = sorted(set(only) - {suite for suite, _ in suites} - {fault for _, fault in faults})
        if unknown:
            stop('not in this tree, or not for a part: ' + ', '.join(unknown) + '.')
        suites, faults, left = [unit for unit in suites if unit[0] in only], [unit for unit in faults if unit[1] in only], []
    units = [(costs.get(f'suite:{suite}', 60) * runs, 'suite', suite, runs) for suite, runs in suites]
    units += [(costs.get(f'fault:{fault}', DEFAULT.get(planter, 60)), planter, fault, 0) for planter, fault in faults]
    target = max(sum(unit[0] for unit in units) / max(count, 1), 1)
    split = []
    for cost, kind, what, runs in units:
        pieces = min(runs, math.ceil(cost / target)) if kind == 'suite' and runs > 1 else 1
        for piece in range(pieces):
            share = runs // pieces + (1 if piece < runs % pieces else 0) if kind == 'suite' else runs
            split.append((cost * share / runs if kind == 'suite' and runs else cost, kind, what, share))
    parts = [{'id': f'{number + 1:02d}', 'cost': 0, 'rounds': {}, 'faults': {}} for number in range(max(count, 1))]
    for cost, kind, what, runs in sorted(split, key=lambda unit: (-unit[0], unit[2])):
        part = min(parts, key=lambda each: (each['cost'], each['id']))
        part['cost'] += cost
        if kind == 'suite':
            part['rounds'][what] = part['rounds'].get(what, 0) + runs
        else:
            part['faults'].setdefault(kind, []).append(what)
    # A part runs its suites by their rounds, so the runner is called once for each number of rounds it holds.
    for part in parts:
        grouped = {}
        for suite, runs in sorted(part.pop('rounds').items()):
            grouped.setdefault(str(runs), []).append(suite)
        part['runs'], part['cost'] = grouped, round(part['cost'])
    parts = [part for part in parts if part['runs'] or part['faults']]
    return {'product': name, 'runner': runner, 'rounds': rounds, 'parts': parts, 'left': left,
            'suites': {suite: runs for suite, runs in suites}, 'faults': [fault for _, fault in faults], 'cost': round(sum(p['cost'] for p in parts))}


# Run a command inside the machine, in the tree, & keep what it printed. Returns its exit status & how long it took.
def inside(machine, command, logs, name, seconds):
    began = time.time()
    with open(os.path.join(logs, name + '.txt'), 'w', encoding='utf-8') as out:
        out.write('$ ' + command + '\n')
        out.flush()
        status = subprocess.run([CELL, 'in', machine, '--offline', 'timeout', str(seconds), 'bash', '-c', 'cd /srv/tree && ' + command],
                                stdout=out, stderr=subprocess.STDOUT).returncode
    return status, round(time.time() - began)


# Run one part in a machine of its own. Returns the exit status: 0 where all it ran passed, 1 where anything failed.
def part(tree, image, path, logs):
    with open(path, encoding='utf-8') as handle:
        given = json.load(handle)
    _, runner, _, _, planters = product_of(tree)
    planters = {planter: script for planter, script, _ in planters}
    os.makedirs(logs)
    machine = 'part-' + re.sub(r'[^a-z0-9]', '', given['id'])
    if subprocess.run([CELL, 'new', machine, image]).returncode != 0 or subprocess.run([CELL, 'put', machine, tree, 'srv/tree']).returncode != 0:
        stop(f'part {given["id"]} could not make its machine from {image}.')
    status = {'id': given['id'], 'image': image, 'commands': []}
    try:
        for rounds, suites in sorted(given['runs'].items()):
            log = f'suites-{rounds}'
            ended, took = inside(machine, f'bash {runner} --rounds={rounds} --logs=/srv/logs/{log} ' + ' '.join(suites), logs, log, 4 * 3600)
            status['commands'].append({'log': log, 'status': ended, 'seconds': took})
            kept = os.path.join(os.environ.get('CELL_HOME', '/var/cell'), 'machines', machine, 'upper', 'srv', 'logs', log)
            if os.path.isdir(kept):
                shutil.copytree(kept, os.path.join(logs, log))
        for planter, faults in sorted(given['faults'].items()):
            ended, took = inside(machine, f'python3 {planters[planter]} --only=' + ','.join(faults), logs, planter, 4 * 3600)
            status['commands'].append({'log': planter, 'status': ended, 'seconds': took})
    finally:
        subprocess.run([CELL, 'drop', machine])
        with open(os.path.join(logs, 'status.json'), 'w', encoding='utf-8') as handle:
            json.dump(status, handle, indent=1)
    return 0 if all(command['status'] == 0 for command in status['commands']) else 1


# Every line a part's logs hold of the suites & of the faults, as found.
def read_part(folder):
    text = ''
    for name in sorted(os.listdir(folder)):
        if name.endswith('.txt'):
            with open(os.path.join(folder, name), encoding='utf-8', errors='replace') as handle:
                text += handle.read() + '\n'
    return SUITE_LINE.findall(text), FAULT_LINE.findall(text)


# Read every part's logs against the plan, & write summary.txt & costs.json. Returns the exit status.
def gather(path, folder):
    with open(path, encoding='utf-8') as handle:
        planned = json.load(handle)
    runs, faults, missing, costs, timed, ended = {}, {}, [], {}, {}, []
    for given in planned['parts']:
        where = os.path.join(folder, given['id'])
        if not os.path.isfile(os.path.join(where, 'status.json')):
            missing.append(given['id'])
            continue
        with open(os.path.join(where, 'status.json'), encoding='utf-8') as handle:
            ended.extend((given['id'], command['log'], command['status']) for command in json.load(handle)['commands'] if command['status'] != 0)
        suites, lines = read_part(where)
        for verdict, suite, _, seconds in suites:
            runs.setdefault(suite, []).append(verdict)
            timed.setdefault(suite, []).append(int(seconds))
        for verdict, fault, rest in lines:
            faults[fault] = (verdict, rest.strip())
            took = [int(seconds) for seconds in SECONDS.findall(rest)]
            if took:
                costs[f'fault:{fault}'] = sum(took)
    for suite, seconds in timed.items():
        costs[f'suite:{suite}'] = round(sum(seconds) / len(seconds))
    # A command that ended otherwise than 0 fails the run, whatever its lines say, so a planter that stopped early is never a pass.
    report, failed = [f'ENDED     part {number}, {log}, with {status}' for number, log, status in ended], bool(missing or ended)
    for suite, wanted in sorted(planned['suites'].items()):
        verdicts = runs.get(suite, [])
        passed = verdicts.count('PASS')
        if passed == wanted and len(verdicts) == wanted:
            report.append(f'PASS      {suite}  {passed} of {wanted} rounds')
        else:
            failed = True
            said = ', '.join(f'{verdicts.count(word)} {word}' for word in ('FAIL', 'BUSY') if verdicts.count(word))
            report.append(f'FAIL      {suite}  {passed} of {wanted} rounds passed' + (f', {said}' if said else '') + (f', {wanted - len(verdicts)} not run' if len(verdicts) < wanted else ''))
    for fault in planned['faults']:
        verdict, rest = faults.get(fault, ('NOT REPORTED', 'no planter printed a line for it'))
        failed = failed or verdict not in ('CAUGHT', 'SKIPPED')
        report.append(f'{verdict:<9} {fault}  {rest}'[:400])
    count = {word: sum(1 for line in report if line.startswith(word)) for word in ('PASS', 'FAIL', 'CAUGHT', 'MISSED', 'NO PASS', 'REFUSED', 'SKIPPED', 'NOT REPORTED')}
    head = [f'{planned["product"]}: {len(planned["parts"])} parts, {len(missing)} missing' + (f' ({", ".join(missing)})' if missing else '') + '.',
            f'Suites: {count["PASS"]} passed every round, {count["FAIL"]} did not, of {len(planned["suites"])}. '
            f'Faults: {count["CAUGHT"]} caught, {count["MISSED"]} missed, {count["NO PASS"]} no pass, {count["REFUSED"]} refused, '
            f'{count["SKIPPED"]} skipped & {count["NOT REPORTED"]} not reported, of {len(planned["faults"])}.']
    left = [f'LEFT      {item["what"]}  {item["why"]}' for item in planned['left']]
    with open(os.path.join(folder, 'summary.txt'), 'w', encoding='utf-8') as out:
        out.write('\n'.join(head + [''] + report + [''] + left) + '\n' + ('FAILED.' if failed else 'ALL PASSED.') + '\n')
    with open(os.path.join(folder, 'costs.json'), 'w', encoding='utf-8') as out:
        json.dump(costs, out, indent=1, sort_keys=True)
    print('\n'.join(head) + '\n' + ('FAILED.' if failed else 'ALL PASSED.'))
    return 1 if failed else 0


# Read the options, & do what the first word asks.
def main(arguments):
    words = [word for word in arguments if not word.startswith('--')]
    options = dict(word[2:].split('=', 1) for word in arguments if word.startswith('--') and '=' in word)
    if any(word.startswith('--') and '=' not in word for word in arguments) or set(options) - {'rounds', 'parts', 'costs', 'only'}:
        stop('an option it does not know. ' + __doc__.split('\n\n')[1].strip())
    if words[:1] == ['plan'] and len(words) == 2:
        costs = {}
        if options.get('costs'):
            with open(options['costs'], encoding='utf-8') as handle:
                costs = json.load(handle)
        only = [name for name in options.get('only', '').replace(' ', ',').split(',') if name]
        print(json.dumps(plan(words[1], int(options.get('rounds', 10)), int(options.get('parts', 20)), costs, only), indent=1))
        return 0
    if words[:1] == ['part'] and len(words) == 5:
        if os.geteuid() != 0:
            stop('a part runs as root, as cell.sh does.')
        return part(*words[1:])
    if words[:1] == ['gather'] and len(words) == 3:
        return gather(*words[1:])
    stop(__doc__.split('\n\n')[1].strip())


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
