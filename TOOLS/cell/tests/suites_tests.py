#!/usr/bin/env python3
"""Tests of how the test cell's suites step writes each suite, T-PURPLE-010, with no machine.

Usage:
    python3 TOOLS/cell/tests/suites_tests.py CASE

Each CASE plants one way a suite can end, on a final & a release made of empty files, & runs inspect.py's own step_suites on it.
In place of a machine, each run of a suite is answered from the case's list, one answer after another, & the last is kept.
It prints suites.txt & the table's rows, & exits as inspect.py would: 0 with no FAIL, & 1 with one. NCR-0091 is why it is here.

Cases:
    fail-then-4      A suite prints a failed check, & then stops with 4. The release has no copy of it. FAIL.
    stopped-4        A suite stops with 4 & prints no failed check, & the release's copy does the same. SKIP.
    lost-part        A suite stops with 4, & the release's copy passes, so the final lost what it tests. FAIL.
    fail-then-75     A suite prints a failed check, & then says the computer is busy. FAIL.
    busy-then-pass   A suite says the computer is busy, & passes once it is quiet. PASS, & never FLAKY.
    busy-always      A suite says the computer is busy every time. Neither PASS nor FAIL: BUSY, & SEE.
    busy-then-fail   A suite says the computer is busy, & then fails every time. FAIL.
    every-row        test_starter & test_quarantine, which stop with 4 on a tree they are not for, each have a row. SKIP.
"""
import importlib.util
import os
import shutil
import sys
import tempfile
import threading
import types

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location('cell_inspect', os.path.join(HERE, '..', 'inspect.py'))
CELL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CELL)

FAILED = 'FAIL  2.1 a check that failed\ntest_x: 9 checks, 8 passed, 1 failed.\n'
PASSED = 'test_x: 9 checks, 9 passed, 0 failed.\n'
STOPPED = 'STOPPED. What this suite tests is not in this tree.\n'
BUSY = 'STOPPED. This machine is busy.\n'
# Each case: the suites in the final, those in the release, & how each run of a suite ends, by tree & name.
CASES = {
    'fail-then-4': (['test_x'], [], {('final', 'test_x'): [(4, FAILED + STOPPED)]}),
    'stopped-4': (['test_x'], ['test_x'], {('final', 'test_x'): [(4, STOPPED)], ('release', 'test_x'): [(4, STOPPED)]}),
    'lost-part': (['test_x'], ['test_x'], {('final', 'test_x'): [(4, STOPPED)], ('release', 'test_x'): [(0, PASSED)]}),
    'fail-then-75': (['test_x'], [], {('final', 'test_x'): [(75, FAILED + BUSY)]}),
    'busy-then-pass': (['test_x'], [], {('final', 'test_x'): [(75, BUSY), (0, PASSED)]}),
    'busy-always': (['test_x'], [], {('final', 'test_x'): [(75, BUSY)]}),
    'busy-then-fail': (['test_x'], [], {('final', 'test_x'): [(75, BUSY), (1, FAILED)]}),
    'every-row': (['test_starter', 'test_quarantine'], ['test_starter', 'test_quarantine'],
                  {(tree, name): [(4, STOPPED)] for tree in ('final', 'release') for name in ('test_starter', 'test_quarantine')}),
}


class Planted(CELL.Inspection):
    """An inspection whose machines are a list of answers."""

    def __init__(self, final, release, answers):
        self.work, self.logs = tempfile.mkdtemp(prefix='celltest.'), tempfile.mkdtemp(prefix='celltest-logs.')
        self.tag, self.final, self.examples, self.quiet_results = 'v1.0.0', 'final', [], {}
        self.lock, self.failed, self.answers = threading.Lock(), False, answers
        self.pool = types.SimpleNamespace(map=lambda job, jobs: [job(each) for each in jobs])
        for tree, names in (('final', final), ('release', release)):
            os.makedirs(os.path.join(self.work, tree, CELL.TESTS))
            for name in names:
                open(os.path.join(self.work, tree, CELL.TESTS, name + '-cli.php'), 'w').close()

    def loaded(self):
        return None

    def tree(self, commit, name):
        return os.path.join(self.work, name)

    def runner(self, tree, name, path):
        return [tree, name]

    def on(self, tree, command, log, seconds=2400):
        said = self.answers[(command[0], command[1])]
        status, text = said.pop(0) if len(said) > 1 else said[0]
        with open(self.log(log), 'w', encoding='utf-8') as handle:
            handle.write(text)
        return status, text

    def close(self):
        shutil.rmtree(self.work, ignore_errors=True)
        shutil.rmtree(self.logs, ignore_errors=True)


def main(arguments):
    if len(arguments) != 1 or arguments[0] not in CASES:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    final, release, answers = CASES[arguments[0]]
    planted = Planted(final, release, {key: list(value) for key, value in answers.items()})
    try:
        planted.step_suites()
        with open(os.path.join(planted.logs, 'suites.txt'), encoding='utf-8') as handle:
            print('suites.txt:\n' + handle.read(), end='')
        return 1 if planted.failed else 0
    finally:
        planted.close()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
