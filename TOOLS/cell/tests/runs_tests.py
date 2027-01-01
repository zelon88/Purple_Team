#!/usr/bin/env python3
"""Tests of how runs.py splits a run into parts & reads them back, T-PURPLE-013, with no machine & no GitHub.

Usage:
    python3 TOOLS/cell/tests/runs_tests.py CASE

Each CASE makes a small tree, or the logs of parts as a part writes them, & runs runs.py on them. It prints what runs.py said, &
exits as it did. NCR-0091 is why a part that is missing, a round not run & a fault nobody reported each fail the run.

Cases:
    plan             A tree of three suites, one long, two lists of faults & costs. The long suite's rounds go to two parts.
    plan-only        The same tree, with --only naming one suite & one fault. Nothing else is planned.
    only-unknown     --only naming what the tree does not hold. Exit 2.
    all-passed       Two parts, every round passed & every fault caught. Exit 0.
    part-missing     A part planned & never run. Exit 1.
    round-failed     One round of one suite failed. Exit 1.
    round-not-run    A suite ran fewer rounds than it was planned for. Exit 1.
    not-reported     A fault no planter printed a line for. Exit 1.
    planter-stopped  A planter that ended with 2, whatever it printed. Exit 1.
    fault-missed     A fault its suite did not catch. Exit 1.
    no-tree          A folder that is no product's tree. Exit 2.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, '..', 'runs.py')
PLAN = {'product': 'HRConvert2', 'runner': 'Documentation/Build/hrconvert2-run-suites.sh', 'rounds': 2,
        'parts': [{'id': '01', 'cost': 0, 'runs': {'2': ['test_gate']}, 'faults': {'faults': ['F01']}},
                  {'id': '02', 'cost': 0, 'runs': {'2': ['test_kernel'], '1': ['hrconvert2-test-addresses']}, 'faults': {'engine': ['E36']}}],
        'left': [{'what': 'F09', 'why': 'planted in an installation, installed'}],
        'suites': {'test_gate': 2, 'test_kernel': 2, 'hrconvert2-test-addresses': 1}, 'faults': ['F01', 'E36'], 'cost': 0}
PASSED = {'01': {'suites-2': 'PASS  test_gate  exit 0 in 1 s: test_gate: 151 checks\nPASS  test_gate  exit 0 in 1 s: test_gate: 151 checks\n',
                 'faults': 'CAUGHT   F01 T-HRCONVERT2-001 hrconvert2-test-addresses-cli.php: a fault  [exit 1 in 0 s, & exit 0 in 0 s once taken out]\n'},
          '02': {'suites-2': 'PASS  test_kernel  exit 0 in 3 s: x\nPASS  test_kernel  exit 0 in 3 s: x\n',
                 'suites-1': 'PASS  hrconvert2-test-addresses  exit 0 in 0 s: x\n',
                 'engine': 'CAUGHT   E36     test_limits: a fault  [exit 1]\n'}}


# Writes the logs of each part given, as a part writes them, with its commands' statuses.
def logs(folder, parts, statuses=None):
    for part, files in parts.items():
        os.makedirs(os.path.join(folder, part))
        for name, text in files.items():
            with open(os.path.join(folder, part, name + '.txt'), 'w', encoding='utf-8') as handle:
                handle.write(text)
        commands = [{'log': name, 'status': (statuses or {}).get((part, name), 0), 'seconds': 1} for name in files]
        with open(os.path.join(folder, part, 'status.json'), 'w', encoding='utf-8') as handle:
            json.dump({'id': part, 'commands': commands}, handle)


# Writes a small tree of a product: its core, three suites, one own suite, & two lists of faults, one planted in an installation.
def tree(folder):
    os.makedirs(os.path.join(folder, 'Documentation/Build/Tests'))
    for name in ('convertCore.php', 'Documentation/Build/hrconvert2-test-addresses-cli.php'):
        open(os.path.join(folder, name), 'w').close()
    for suite in ('test_gate', 'test_kernel', 'test_budgets', 'test_starter'):
        open(os.path.join(folder, 'Documentation/Build/Tests', suite + '-cli.php'), 'w').close()
    with open(os.path.join(folder, 'Documentation/Build/hrconvert2-faults.txt'), 'w') as handle:
        handle.write('FAULT F01\nTool: T-HRCONVERT2-001 x\n\nFAULT F09\nWhere: installed\nTool: T-HRCONVERT2-010 x\n')
    with open(os.path.join(folder, 'Documentation/Build/engine-faults.txt'), 'w') as handle:
        handle.write('FAULT E10\nSuite: test_starter\n\nFAULT E36\nSuite: test_limits\n\nFAULT E100\nSuite: test_dyno\n\nFAULT E110\nSuite: test_kernel\n')


# Runs one case & returns runs.py's exit status.
def main(arguments):
    cases = ('plan', 'plan-only', 'only-unknown', 'all-passed', 'part-missing', 'round-failed', 'round-not-run', 'not-reported', 'planter-stopped', 'fault-missed', 'no-tree')
    if len(arguments) != 1 or arguments[0] not in cases:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    case, work = arguments[0], tempfile.mkdtemp(prefix='runs-')
    try:
        if case in ('plan', 'plan-only', 'only-unknown', 'no-tree'):
            if case != 'no-tree':
                tree(work)
                with open(os.path.join(work, 'costs.json'), 'w') as handle:
                    json.dump({'suite:test_budgets': 300, 'suite:test_gate': 10, 'suite:test_kernel': 10}, handle)
            only = {'plan-only': ['--only=test_gate,F01'], 'only-unknown': ['--only=test_gate,F77']}.get(case, [])
            ran = subprocess.run([sys.executable, '-I', RUNS, 'plan', work, '--rounds=10', '--parts=3', '--costs=' + os.path.join(work, 'costs.json'), *only], capture_output=True, text=True) \
                if case != 'no-tree' else subprocess.run([sys.executable, '-I', RUNS, 'plan', work], capture_output=True, text=True)
            if case != 'no-tree' and ran.returncode == 0:
                planned = json.loads(ran.stdout)
                rounds = {}
                for part in planned['parts']:
                    for runs, suites in part['runs'].items():
                        for suite in suites:
                            rounds.setdefault(suite, []).append(int(runs))
                print('rounds by part: ' + ', '.join(f'{suite} {"+".join(map(str, runs))}' for suite, runs in sorted(rounds.items())))
                print('faults: ' + ', '.join(planned['faults']) + '; left: ' + ', '.join(item['what'] for item in planned['left']))
            print(ran.stdout[-400:] if ran.returncode != 0 else '', ran.stderr, sep='', end='')
            return ran.returncode
        plan, parts, statuses = json.loads(json.dumps(PLAN)), json.loads(json.dumps(PASSED)), {}
        if case == 'part-missing':
            del parts['02']
        elif case == 'round-failed':
            parts['01']['suites-2'] = 'PASS  test_gate  exit 0 in 1 s: x\nFAIL  test_gate  exit 1 in 1 s: test_gate: 151 checks, 150 passed, 1 failed.\n'
            statuses[('01', 'suites-2')] = 1
        elif case == 'round-not-run':
            parts['02']['suites-2'] = 'PASS  test_kernel  exit 0 in 3 s: x\n'
        elif case == 'not-reported':
            parts['02']['engine'] = ''
        elif case == 'planter-stopped':
            statuses[('02', 'engine')] = 2
        elif case == 'fault-missed':
            parts['01']['faults'] = 'MISSED   F01 T-HRCONVERT2-001 x: a fault  [with the fault: exit 0]\n'
            statuses[('01', 'faults')] = 1
        logs(work, parts, statuses)
        with open(os.path.join(work, 'plan.json'), 'w') as handle:
            json.dump(plan, handle)
        ran = subprocess.run([sys.executable, '-I', RUNS, 'gather', os.path.join(work, 'plan.json'), work], capture_output=True, text=True)
        print(ran.stdout, ran.stderr, sep='', end='')
        if os.path.isfile(os.path.join(work, 'summary.txt')):
            with open(os.path.join(work, 'summary.txt'), encoding='utf-8') as handle:
                print(handle.read(), end='')
        return ran.returncode
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
