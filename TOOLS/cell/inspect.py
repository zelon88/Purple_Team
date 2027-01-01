#!/usr/bin/env python3
"""The machine's part of an inspection, WI-003 step 1. It runs in the test cell, cell.sh, & prints a short table.

Usage, as root:
    inspect.py prepare <Product> <clone> <tag>
        Install a released version by its own documents on a clean machine, & keep it as the image <product>-<tag>. Once for each release.
        <product>-<tag>-tests is the same with what the suites need beside it.
    inspect.py <Product> <clone> <tag> <final> [--in=CLONE] [--keep=IMAGE] [--only=STEP,STEP] [--without=STEP,STEP] [--logs=FOLDER] [--lanes=N] [--canon=CLONE]
               [--faults=F01,F02]
        Inspect <final> against the newest release, <tag>. <clone> is a clone of the product, which holds the tag. --in names the clone that
        holds the final where that is another one, such as Town_Archive's. --keep keeps the upgraded server as an image, for whoever tries
        what is new. --canon names a clone of HRProprietary for the drift check. Without it, one beside <clone> is used. --faults names
        the faults the step faults plants.

<Product> is HRConvert2, HRCloud3, HRProtect or HRProprietary. HRProprietary is a kit, so what is installed is its Example's assembly, &
its suites run on every example it holds.

Steps:
    tree       The final's tree, & that it holds no link or submodule, no file anybody may write, & no config.php where the release has none.
    gates      Each static checker, the document checker, the message checker & the approvals, on the final & on the release.
    register   This repository's own checks of a product: approval_check.py & drift_check.py.
    suites     Every suite once, each on a machine of its own. One that fails is run twice more, alone. One that needs a quiet computer
               is run before anything else. One that printed a failed check failed, whatever status it ended with. One that found the
               computer too busy to judge, 75, is run again alone once the others are done, & is neither a pass nor a failure until
               it has run on a quiet one. Every suite of the tree has a row, & one that stopped with 4 for a part the tree does not
               hold is SKIP, with its own reason.
    upgrade    From the installed release by hand, as its documents say, with settings an administrator changed & an account of theirs.
    update     The same by -u, with inside/github.sh answering for GitHub.
    use        The product's own end to end test, on what the upgrade left, where it has one.
    faults     The faults --faults names, each planted by the product's own planter in what the upgrade left, --installed, &
               judged by the test its list names, from 1/1/2027. The planter's verdicts are its own. PASS where it ends with 0.
    install    The documented install of the final on a clean machine. It builds what the documents have it build, so it takes longest.

Verdicts:
    PASS     It passed.
    FAIL     It failed, & the release does not. This is the final's.
    OLDER    It failed, & so does the release, the same way. It holds nothing, by WI-003. It is for the next version.
    FLAKY    A suite failed once & then passed. That is a finding about the test.
    SEE      Nothing failed, but the line says something to look at.
    SKIP     It was not run, & the line says why.

Each step's output is in the logs folder, with summary.txt for the table & suites.txt for each suite's own last line. suites.txt
writes each suite PASS, FAIL, SKIP, or BUSY where it never had a quiet computer.
Exit 0: no FAIL. 1: a FAIL. 2: it could not start.
"""
import concurrent.futures
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CELL = os.path.join(HERE, 'cell.sh')
INSIDE = os.path.join(HERE, 'inside')
TOOLS = os.path.dirname(HERE)
STEPS = ('tree', 'gates', 'register', 'suites', 'upgrade', 'update', 'use', 'faults', 'install')
# The name a product installs itself under, the file its commands are given to, what its address answers a stranger & whether it is a kit.
# A kit's are its Example's. HRProtect serves no page, so it refuses every request.
PRODUCTS = {
    'HRConvert2': ('HRConvert2', 'convertCore.php', '200', False),
    'HRCloud3': ('HRCloud3', 'cloudCore.php', '200', False),
    'HRProtect': ('HRProtect', 'protectCore.php', '403', False),
    'HRProprietary': ('HRConvert2', 'convertCore.php', '200', True),
}
GATES = ('check.py', 'check.sh', 'doccheck.py', 'messages-cli.php', 'approvals.py')
# What the approvals gate prints that is known & waits for a work order or an audit: WO-0008, & a dependency nobody has audited yet.
KNOWN_APPROVALS = ('OFFPOLICY', 'UNAUDITED')
# What the suites need of a machine beyond what an installation does, by NCR-0034. It goes in an image of its own, so that the
# upgrade is tried on a machine that holds what the documents install & no more.
TEST_PACKAGES = ('php-cgi', 'php-mbstring', 'php-xml')
# A product whose -u installs no release yet, & where that is written. The step is run again once this line is gone.
NO_UPDATE = {'HRCloud3': 'Its -u installs no release yet, as its README.md says. NCR-0042.',
             'HRProprietary': 'No installation updates from the kit\'s own tags. NCR-0016 item 7.'}
TESTS = 'Documentation/Build/Tests'
# Suites that judge what a program does on a computer with nothing else to do. They run first, one at a time, before any load.
QUIET = ('test_listener',)
# How a suite says what it is not: 4, what it tests is not in this tree, & 75, this computer is too busy to judge, SOP-007.
ABSENT, BUSY = 4, 75
# The line canon's test library prints for a check that failed: FAIL, two spaces & the check's label.
FAILED_CHECK = re.compile(r'^FAIL  \S.*$', re.M)


class CannotStart(Exception):
    pass


def run(command, log=None, **options):
    """Run a command, with what it says in a log where one is named. Returns its exit status & its text."""
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, **options)
    text = result.stdout.decode('utf-8', 'replace')
    if log:
        with open(log, 'w', encoding='utf-8') as handle:
            handle.write(text)
    return result.returncode, text


def git(clone, *arguments):
    status, text = run(['git', '-C', clone, *arguments])
    if status != 0:
        raise CannotStart(text.strip().splitlines()[0] if text.strip() else 'git failed')
    return text.strip()


def last_line(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[-1].removeprefix('=== ')[:240] if lines else 'It said nothing.'


def ended(status, text):
    """How a suite ended. One that printed a failed check failed, whatever status it ended with, NCR-0091: a stop or a busy
    computer after a failure hides nothing."""
    return 1 if status in (0, ABSENT, BUSY) and FAILED_CHECK.search(text) else status


def count_line(text):
    """The line a test counts its checks on, or its last where it counts none."""
    counts = [line.strip() for line in text.splitlines() if re.search(r'\d+ checks?\b.*passed|STOPPED|\d+ [a-z]+ tested', line)]
    return (counts[-1] if counts else last_line(text))[:170]


class Bench:
    """The machines one run makes, all of them gone when it ends."""

    def __init__(self, name):
        self.name, self.count, self.machines, self.images, self.lock = name, 0, [], [], threading.Lock()

    def machine(self, image):
        with self.lock:
            self.count += 1
            name = f'{self.name}-{self.count}'
        status, text = run([CELL, 'new', name, image])
        if status != 0:
            raise CannotStart(text.strip())
        with self.lock:
            self.machines.append(name)
        return name

    def put(self, machine, source, target):
        status, text = run([CELL, 'put', machine, source, target])
        if status != 0:
            raise CannotStart(text.strip())

    def keep(self, machine, image, for_good=False):
        status, text = run([CELL, 'keep', machine, image])
        if status != 0:
            raise CannotStart(text.strip())
        if not for_good:
            self.images.append(image)

    def drop(self, machine):
        run([CELL, 'drop', machine])
        with self.lock:
            self.machines.remove(machine)

    def close(self):
        for machine in list(self.machines):
            self.drop(machine)
        for image in reversed(self.images):
            run([CELL, 'rmi', image])


class Inspection:
    def __init__(self, product, clone, tag, final, logs, lanes, canon, holder, kept):
        self.product, self.clone, self.tag, self.final, self.logs, self.lanes, self.canon = product, os.path.abspath(clone), tag, final, logs, lanes, canon
        self.application, self.core, self.page, self.kit = PRODUCTS[product]
        self.holder, self.kept = os.path.abspath(holder or clone), kept
        self.image = f'{product}-{tag}'.lower()
        self.work = tempfile.mkdtemp(prefix='inspect.')
        self.bench = Bench(f'inspect-{os.getpid()}')
        self.failed, self.upgraded, self.lock = False, None, threading.Lock()

    def close(self):
        self.bench.close()
        shutil.rmtree(self.work, ignore_errors=True)

    def say(self, step, what, verdict, began, detail):
        """One row of the table."""
        line = f'{step:<9} {what:<36} {verdict:<6} {time.time() - began:>4.0f} s  {detail}'
        with self.lock:
            print(line, flush=True)
            with open(os.path.join(self.logs, 'summary.txt'), 'a', encoding='utf-8') as handle:
                handle.write(line + '\n')
            self.failed = self.failed or verdict == 'FAIL'

    def log(self, name):
        return os.path.join(self.logs, re.sub(r'[^A-Za-z0-9._-]+', '-', name) + '.log')

    def tree(self, commit, name):
        """Unpack a commit as a release of it is unpacked."""
        folder = os.path.join(self.work, name)
        if not os.path.isdir(folder):
            os.mkdir(folder)
            packed = subprocess.Popen(['git', '-C', self.holder if name == 'final' else self.clone, '-c', 'tar.umask=022', 'archive', commit], stdout=subprocess.PIPE)
            subprocess.run(['tar', '-x', '-C', folder], stdin=packed.stdout, check=True)
            if packed.wait() != 0:
                raise CannotStart(f'{commit} could not be unpacked.')
        return folder

    def assembled(self, tree, example, name):
        """One of a kit's examples as an application, or the tree itself where the product is one."""
        if not self.kit:
            return tree
        folder = os.path.join(self.work, name)
        if not os.path.isdir(folder):
            status, text = run(['bash', f'{TESTS}/assemble-example.sh', folder, example], cwd=tree)
            if status != 0:
                raise CannotStart(f'The {example} could not be assembled: {last_line(text)}')
        return folder

    def inside(self, machine, command, log, online=False, seconds=7200):
        return run([CELL, 'in', machine, *([] if online else ['--offline']), 'timeout', str(seconds), *command], self.log(log))

    # The steps.

    def prepare(self):
        began = time.time()
        machine = self.bench.machine('base')
        self.bench.put(machine, self.assembled(self.tree(self.tag, 'release'), 'HRConvert2', 'release-application'), 'root/tree')
        self.bench.put(machine, os.path.join(INSIDE, 'install.sh'), 'root/install.sh')
        self.bench.put(machine, os.path.join(INSIDE, 'look.sh'), 'root/look.sh')
        status, text = self.inside(machine, ['bash', '/root/install.sh', self.application, self.core], 'prepare-install', online=True)
        if status != 0:
            raise CannotStart(f'{self.product} {self.tag} did not install. {last_line(text)} See {self.log("prepare-install")}')
        status, text = self.inside(machine, ['bash', '/root/look.sh', self.application, self.core, self.page], 'prepare-look')
        self.bench.keep(machine, self.image, for_good=True)
        needs, said = self.inside(machine, ['env', 'DEBIAN_FRONTEND=noninteractive', 'apt-get', 'install', '-y', '-qq', *TEST_PACKAGES], 'prepare-tests', online=True)
        if needs != 0:
            raise CannotStart(f'What the suites need could not be installed. {last_line(said)}')
        self.bench.keep(machine, self.image + '-tests', for_good=True)
        print(f'{self.image}: made in {time.time() - began:.0f} seconds. {last_line(text)}')
        return 0 if status == 0 else 1

    def step_tree(self):
        began = time.time()
        final, release = self.tree(self.final, 'final'), self.tree(self.tag, 'release')
        # Git says what a file is. An unpacked link may be a plain file, because some computers' tar is careful with one.
        modes = [line.split(' ', 1)[0] for line in git(self.holder, 'ls-tree', '-r', self.final).splitlines()]
        links, loose = sum(1 for mode in modes if mode not in ('100644', '100755')), 0
        for folder, folders, names in os.walk(final):
            loose += sum(1 for name in names + folders if os.lstat(os.path.join(folder, name)).st_mode & 0o022)
        settings = 'Resources/config.php'
        added = os.path.exists(os.path.join(final, settings)) and not os.path.exists(os.path.join(release, settings))
        self.say('tree', 'the delivery', 'FAIL' if links or loose or added else 'PASS', began,
                 f'{git(self.holder, "rev-parse", self.final + "^{tree}")}, {len(modes)} files, {links} link(s), {loose} that anybody may write'
                 + (', & a config.php the release has none of' if added else ''))

    def loaded(self):
        """An image of the installed release that holds every tree a check runs from, so each check has a machine of its own at once."""
        with self.lock:
            if not hasattr(self, 'holding'):
                self.examples = [name for name in sorted(os.listdir(os.path.join(self.tree(self.final, 'final'), 'Example')))] if self.kit else []
                machine = self.bench.machine(self.image + '-tests')
                # The trees are where an account with no rights can read them, because the tools give up root's.
                for name, commit in (('final', self.final), ('release', self.tag)):
                    self.bench.put(machine, self.tree(commit, name), f'srv/{name}')
                    for example in self.examples:
                        if os.path.isdir(os.path.join(self.tree(commit, name), 'Example', example)):
                            self.bench.put(machine, self.assembled(self.tree(commit, name), example, f'{name}-{example}'), f'srv/{name}-{example}')
                self.holding = f'{self.bench.name}-trees'
                self.bench.keep(machine, self.holding)
        return self.holding

    def on(self, tree, command, log, seconds=2400):
        """Run a command from a tree, on a machine of its own."""
        machine = self.bench.machine(self.loaded())
        try:
            return self.inside(machine, ['bash', '-c', 'cd "$0" && exec "$@"', f'/srv/{tree}', *command], log, seconds=seconds)
        finally:
            self.bench.drop(machine)

    def step_gates(self):
        folder, found = os.path.join(self.tree(self.final, 'final'), 'Documentation/Build'), {}
        # The Engine's own names come first, because an older name only hands over to the new one.
        for name in sorted(os.listdir(folder), key=lambda name: (not name.startswith('engine-'), name)):
            for job in GATES:
                if name.endswith('-' + job):
                    found.setdefault(job, name)
        self.loaded()
        jobs = [(found[job], job, tree) for job in GATES if job in found for tree in [f'-{example}' for example in self.examples] or ['']
                # A kit's documents speak of its whole Example, so they are held to that one alone.
                if not (job == 'doccheck.py' and tree and tree != '-HRConvert2')]
        list(self.pool.map(lambda job: self.gate(*job), jobs))

    def gate(self, name, job, tree):
        began, path = time.time(), f'Documentation/Build/{name}'
        command = {'py': ['python3', '-I', path], 'sh': ['bash', path], 'php': ['php', path]}[name.rsplit('.', 1)[-1]] + (['--check'] if job == 'approvals.py' else [])
        what = name + (f' {tree[1:]}' if tree else '')
        status, text = self.on(f'final{tree}', command, f'gates-{what}')
        if job == 'approvals.py':
            states = re.findall(r'^  ([A-Z]+) ', text, re.M)
            known = {state: states.count(state) for state in KNOWN_APPROVALS if state in states}
            others = [state for state in states if state not in KNOWN_APPROVALS]
            verdict = 'PASS' if not others and (states or status == 0) else 'FAIL'
            self.say('gates', what, verdict, began, f'{len(others)} to look at' + ''.join(f', {count} {state}' for state, count in known.items()) + (', known' if known else ''))
            return
        if status == 0:
            self.say('gates', what, 'PASS', began, last_line(text))
            return
        before, older = self.on(f'release{tree}', command, f'gates-{what}-release')
        new = self.new_in(text, older)
        if before != 0 and not new:
            self.say('gates', what, 'OLDER', began, f'The same as {self.tag}. {last_line(text)}')
        else:
            self.say('gates', what, 'FAIL', began, f'{len(new)} line(s) {self.tag} does not have, the first: {new[0] if new else last_line(text)}'[:230])

    @staticmethod
    def new_in(text, older):
        """The lines one run said that an older one did not, but for what differs between any two: numbers, & the folder it ran in."""
        def plain(line):
            return re.sub(r'\d+', '#', re.sub(r'/srv/(final|release)', '', line)).strip()
        known = {plain(line) for line in older.splitlines()}
        return [line.strip() for line in text.splitlines() if re.search('[A-Za-z]', line) and plain(line) not in known]

    def step_register(self):
        began = time.time()
        final = self.tree(self.final, 'final')
        status, text = run([sys.executable, os.path.join(TOOLS, 'approval_check.py'), self.product, final], self.log('register-approvals'))
        self.say('register', 'approval_check.py', 'PASS' if status == 0 else 'FAIL', began, last_line(text))
        began = time.time()
        if self.kit:
            self.say('register', 'drift_check.py', 'SKIP', began, 'Canon\'s copy is the one the others are held to.')
            return
        beside = os.path.dirname(self.clone)
        canon = self.canon or next((os.path.join(beside, name) for name in sorted(os.listdir(beside)) if name.lower() == 'hrproprietary'), None)
        if not canon:
            self.say('register', 'drift_check.py', 'SKIP', began, 'No clone of HRProprietary was named, by --canon, & none is beside the product\'s.')
            return
        # The check reads every product at once. Here it is handed canon & this one alone.
        clones, manifest = os.path.join(self.work, 'clones'), os.path.join(self.work, 'manifest.txt')
        os.makedirs(clones, exist_ok=True)
        # What canon has published, whatever that clone has checked out. --shared lets the copy use the clone's own objects.
        status, published = run(['git', '-C', canon, 'rev-parse', '--verify', '--quiet', 'origin/HEAD^{commit}'])
        copy = os.path.join(clones, 'HRProprietary')
        git(canon, 'clone', '-q', '--shared', '--no-checkout', os.path.abspath(canon), copy)
        git(copy, 'checkout', '-q', '--detach', published.strip() if status == 0 else git(canon, 'rev-parse', 'HEAD'))
        os.symlink(final, os.path.join(clones, self.product))
        with open(os.path.join(TOOLS, 'drift_manifest.txt'), encoding='utf-8') as source, open(manifest, 'w', encoding='utf-8') as target:
            for line in source:
                if not line.startswith('also '):
                    target.write(f'repos HRProprietary {self.product}\n' if line.startswith('repos ') else line)
        status, text = run([sys.executable, os.path.join(TOOLS, 'drift_check.py'), clones, manifest], self.log('register-drift'))
        said = {word: len(re.findall(rf'^{word} +{self.product}/', text, re.M)) for word in ('OK', 'UNRECON', 'BEHIND', 'FAIL')}
        self.say('register', 'drift_check.py', 'PASS' if status == 0 else 'FAIL', began, ', '.join(f'{count} {word}' for word, count in said.items() if count) + f', against canon at {git(copy, "rev-parse", "--short", "HEAD")}')

    def runner(self, tree, name, path):
        """The command a suite is run by. Its own header names the runner, but test_install's leaves it to the products', which all use this one."""
        if not path.startswith(TESTS):
            return ['php', path]
        with open(os.path.join(self.work, tree, path), encoding='utf-8', errors='replace') as handle:
            header = handle.read(16384)
        installs = name == 'test_install' or re.search(r'contained-install\.sh php \S*' + re.escape(name), header)
        # Some of a product's own suites are handed the tree they test, & the command in their header ends with it.
        named = [f'/srv/{tree}'] if re.search(re.escape(name) + r'-cli\.php (TREE|/path/to/\S+)[ \t]*$', header, re.M) else []
        return ['bash', f'{TESTS}/contained-install.sh' if installs else f'{TESTS}/contained.sh', 'php', path, *named]

    def suite(self, tree, name, path):
        """Run one suite. Returns how it ended, how long it took & its last line, or the first check it failed where it ended as
        though none had."""
        began = time.time()
        status, text = self.on(tree, self.runner(tree, name, path), f'suite-{tree}-{name}')
        line = count_line(text)
        if ended(status, text) != status:
            line = f'{FAILED_CHECK.search(text).group(0).strip()[:120]}, & then it ended with {status}'
        return ended(status, text), time.time() - began, line

    def all_suites(self):
        """Every suite of every tree under test: the tree, the suite's name & its path."""
        self.loaded()
        trees = {f'final-{example}': os.path.join(self.work, f'final-{example}') for example in self.examples} or {'final': self.tree(self.final, 'final')}
        jobs = []
        for tree, folder in trees.items():
            for place in (TESTS, 'Documentation/Build'):
                for file in sorted(os.listdir(os.path.join(folder, place))):
                    name = file.removesuffix('-cli.php')
                    if not re.match(r'(test_|[a-z0-9]+-test-)[A-Za-z0-9_-]+-cli\.php$', file):
                        continue
                    jobs.append((tree, name, f'{place}/{file}'))
        return jobs

    def step_suites(self):
        began, jobs = time.time(), self.all_suites()
        results = dict(self.quiet_results)
        # The ones that take longest lead, so that none of them is left to run alone at the end.
        loud = sorted((job for job in jobs if job not in results), key=lambda job: (not re.search(r'pdf_pages|hrcloud3|userkeys|fallback|administration|storage', job[1]), job))
        results.update(zip(loud, self.pool.map(lambda job: self.suite(*job), loud)))
        # A suite that found the computer too busy to judge is run again, alone, now the others are done. It is neither a pass nor a
        # failure until it has run on a quiet one, SOP-007 & NCR-0091.
        quieted, busy = set(), set()
        for job in sorted(job for job, (status, _, _) in results.items() if status == BUSY):
            for _ in range(2):
                results[job] = self.suite(*job)
                if results[job][0] != BUSY:
                    quieted.add(job)
                    break
            else:
                busy.add(job)
        # A suite ends with 4 where what it tests is not there. That is no failure where it ran on another of a kit's examples, or where the
        # release has none of it either. Where the release has it & the final does not, the final lost something.
        passed_somewhere = {name for (_, name, _), (status, _, _) in results.items() if status == 0}
        unmeant = set()
        for job in [job for job, (status, _, _) in results.items() if status == ABSENT]:
            tree, name, path = job
            before = tree.replace('final', 'release', 1)
            if name in passed_somewhere or not os.path.exists(os.path.join(self.work, before, path)) \
                    or ended(*self.on(before, self.runner(before, name, path), f'suite-{tree}-{name}-release')) == ABSENT:
                unmeant.add(job)
        with open(os.path.join(self.logs, 'suites.txt'), 'w', encoding='utf-8') as handle:
            for job, (status, seconds, line) in sorted(results.items()):
                handle.write(f'{"PASS" if status == 0 else "SKIP" if job in unmeant else "BUSY" if job in busy else "FAIL"}  {job[0]}  {job[1]}  {seconds:.0f} s  {line}\n')
        for job in sorted(busy):
            self.say('suites', f'{job[1]} {job[0][6:]}'.strip(), 'SEE', began, f'It found the computer too busy to judge, 75, all 3 times. Run it alone on a quiet one. {results[job][2]}')
        for job, (status, _, line) in sorted(results.items()):
            if status == 0 or job in unmeant or job in busy:
                continue
            tree, name, path = job
            again = [self.suite(*job)[0] == 0 for _ in range(2)]
            if any(again):
                self.say('suites', f'{name} {tree[6:]}'.strip(), 'FLAKY', began, f'It failed {1 + again.count(False)} of 3 times. {line}')
                continue
            # The release's own copy of the suite, on the release's tree, says whether the fault, or this machine's, is older.
            older, before = False, tree.replace('final', 'release', 1)
            if os.path.exists(os.path.join(self.work, before, path)):
                status, said = self.on(before, self.runner(before, name, path), f'suite-{tree}-{name}-release')
                status = ended(status, said)
                with open(self.log(f'suite-{tree}-{name}'), encoding='utf-8') as handle:
                    failing = '\n'.join(re.findall(r'^.*(?:FAIL|STOPPED).*$', handle.read(), re.M))
                older = status != 0 and not self.new_in(failing, said)
            self.say('suites', f'{name} {tree[6:]}'.strip(), 'OLDER' if older else 'FAIL', began, (f'{self.tag} fails it the same way. ' if older else '') + line)
        passed, meant = sum(1 for status, _, _ in results.values() if status == 0), len(results) - len(unmeant) - len(busy)
        later = sum(1 for job in quieted if results[job][0] == 0)
        self.say('suites', 'all of them', 'PASS' if passed == meant and meant and not busy else 'SEE', began, f'{passed - later} of {meant} passed the first time'
                 + (f', & {later} once the computer was quiet' if later else '') + '. suites.txt has each count'
                 + (f', & {len(unmeant)} whose part of the Engine this tree does not hold' if unmeant else '')
                 + (f', & {len(busy)} that never had a quiet computer' if busy else ''))

    def package(self):
        """The final packed as GitHub packs a tag: beneath one folder named for the repository & the version, with no group-write bit."""
        with self.lock:
            package = os.path.join(self.work, 'release.tar.gz')
            if not os.path.exists(package):
                folder = self.assembled(self.tree(self.final, 'final'), 'HRConvert2', 'final-HRConvert2')
                with open(os.path.join(folder, self.core), encoding='utf-8', errors='replace') as handle:
                    self.version = re.search(r'v\d+\.\d+\.\d+', handle.read()).group(0)
                with open(os.path.join(self.work, 'release.tag'), 'w', encoding='utf-8') as handle:
                    handle.write(self.version + '\n')
                subprocess.run(['tar', '--owner=0', '--group=0', '--mode=go-w', '-C', os.path.dirname(folder), '--transform',
                                f's#^{os.path.basename(folder)}#{self.application}-{self.version[1:]}#', '-czf', package + '.part', os.path.basename(folder)], check=True)
                os.rename(package + '.part', package)
        return package

    def upgrade(self, step, way):
        began = time.time()
        package = self.package()
        machine = self.bench.machine(self.image)
        for name in ('settings.php', 'upgrade.sh', 'look.sh'):
            self.bench.put(machine, os.path.join(INSIDE, name), f'root/{name}')
        self.bench.put(machine, package, 'root/release.tar.gz')
        self.bench.put(machine, os.path.join(self.work, 'release.tag'), 'root/release.tag')
        self.bench.put(machine, os.path.join(INSIDE, 'github.sh'), 'usr/local/bin/curl')
        status, text = self.inside(machine, ['bash', '/root/upgrade.sh', self.application, self.core, way, self.page], step)
        self.say(step, f'{self.tag} to {self.version}', {0: 'PASS', 3: 'SEE'}.get(status, 'FAIL'), began, last_line(text))
        return machine

    def step_upgrade(self):
        self.upgraded = self.upgrade('upgrade', 'hand')
        if self.kept:
            self.bench.keep(self.upgraded, self.kept, for_good=True)

    def step_update(self):
        if self.product in NO_UPDATE:
            self.say('update', 'by -u', 'SKIP', time.time(), NO_UPDATE[self.product])
        else:
            self.upgrade('update', 'self')

    def step_use(self):
        began, folder = time.time(), os.path.join(self.tree(self.final, 'final'), 'Documentation/Build')
        tests = [name for name in sorted(os.listdir(folder)) if name.endswith('-test-e2e.py')]
        if not tests or not self.upgraded:
            self.say('use', 'end to end', 'SKIP', began, f'{self.product} has no end to end test that runs on an installation.' if not tests else 'It runs on what the upgrade leaves, & the upgrade was not run.')
            return
        status, text = self.inside(self.upgraded, ['bash', '-c', 'apachectl start > /dev/null 2>&1; cd "$0" && exec python3 -I "$1" --expect-version="$2"',
                                                   f'/DATA/{self.application}/Application', f'Documentation/Build/{tests[0]}', self.version[1:]], 'use')
        self.say('use', 'end to end', 'PASS' if status == 0 else 'FAIL', began, count_line(text))

    def step_faults(self):
        """The faults a list plants Where: installed, in what the upgrade left. A suite or a planter that needs a tree runs
        elsewhere: runs.py plans a tree's faults, & leaves these out."""
        began, folder = time.time(), f'/DATA/{self.application}/Application'
        planter = f'Documentation/Build/{self.application.lower()}-plant-faults.py'
        if not self.faults:
            self.say('faults', 'planted in the installation', 'SKIP', began, 'None was named. --faults names them.')
            return
        if not self.upgraded:
            self.say('faults', 'planted in the installation', 'SKIP', began, 'They are planted in what the upgrade leaves, & the upgrade was not run.')
            return
        status, text = self.inside(self.upgraded, ['bash', '-c', 'apachectl start > /dev/null 2>&1; cd "$0" && exec python3 -I -B "$1" --only="$2" --installed="$0"',
                                                   folder, planter, ','.join(self.faults)], 'faults', seconds=4 * 3600)
        verdicts = re.findall(r'^(CAUGHT|MISSED|NO PASS|REFUSED|SKIPPED)\s+([A-Z]\d+)\b', text, re.M)
        told = ', '.join(f'{sum(1 for word, _ in verdicts if word == kind)} {kind}' for kind in ('CAUGHT', 'MISSED', 'NO PASS', 'REFUSED', 'SKIPPED'))
        unheard = [fault for fault in self.faults if fault not in {name for _, name in verdicts}]
        self.say('faults', f'{len(self.faults)} planted in the installation', 'PASS' if status == 0 and not unheard else 'FAIL', began,
                 f'{told}.' + (f' Not reported: {", ".join(unheard)}.' if unheard else '') + f' The planter ended with {status}.')

    def step_install(self):
        began = time.time()
        machine = self.bench.machine('base')
        self.bench.put(machine, self.assembled(self.tree(self.final, 'final'), 'HRConvert2', 'final-HRConvert2'), 'root/tree')
        for name in ('install.sh', 'look.sh'):
            self.bench.put(machine, os.path.join(INSIDE, name), f'root/{name}')
        installed, _ = self.inside(machine, ['bash', '/root/install.sh', self.application, self.core], 'install', online=True)
        looks, text = self.inside(machine, ['bash', '/root/look.sh', self.application, self.core, self.page], 'install-look')
        missing = re.findall(r'^  (\S.*?)  +(?:FAILED|MISSING|ABSENT|NOT READY)', text, re.M)
        self.say('install', 'a clean machine', 'PASS' if installed == 0 and looks == 0 else 'FAIL', began,
                 f'The installer exits {installed}. {last_line(text)}' + (f' Not there: {"; ".join(missing)}.' if missing else ''))

    def everything(self, wanted):
        print(f'{self.product} {self.final}, {git(self.holder, "rev-parse", "--short", self.final + "^{commit}")}, against {self.tag}. Logs: {self.logs}')
        began = time.time()
        self.quiet_results = {job: self.suite(*job) for job in self.all_suites() if job[1] in QUIET} if 'suites' in wanted else {}
        with concurrent.futures.ThreadPoolExecutor(self.lanes) as self.pool:
            for step in STEPS:
                if step not in wanted:
                    continue
                try:
                    getattr(self, 'step_' + step)()
                except (CannotStart, OSError, subprocess.CalledProcessError) as reason:
                    self.say(step, 'it could not be run', 'FAIL', began, str(reason)[:200])
        print(f'{"A FAIL. See the lines above." if self.failed else "No FAIL."} {time.time() - began:.0f} seconds. Logs: {self.logs}')
        return 1 if self.failed else 0


def main(arguments):
    words = [argument for argument in arguments if not argument.startswith('--')]
    options = dict(argument[2:].split('=', 1) if '=' in argument else (argument[2:], '') for argument in arguments if argument.startswith('--'))
    preparing = words[:1] == ['prepare']
    words = words[1:] if preparing else words
    unknown = [name for name in options if name not in ('in', 'keep', 'only', 'without', 'logs', 'lanes', 'canon', 'faults')]
    if len(words) != (3 if preparing else 4) or unknown or words[0] not in PRODUCTS:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    product, clone, tag = words[:3]
    wanted = [step for step in STEPS if step in (options.get('only') or ','.join(STEPS)).split(',') and step not in options.get('without', '').split(',')]
    inspection = None
    try:
        if os.geteuid() != 0:
            raise CannotStart('Run it as root.')
        for holder, commit in ((clone, tag), (options.get('in') or clone, words[-1])):
            if run(['git', '-C', holder, 'rev-parse', '--verify', '--quiet', commit + '^{commit}'])[0] != 0:
                raise CannotStart(f'{holder} has no commit {commit}.')
        logs = os.path.abspath(options.get('logs') or tempfile.mkdtemp(prefix=f'inspect-{product}-'))
        if options.get('logs'):
            os.makedirs(logs)
        inspection = Inspection(product, clone, tag, words[-1], logs, int(options.get('lanes') or os.cpu_count() or 1), options.get('canon'), options.get('in'), options.get('keep'))
        inspection.faults = [name for name in options.get('faults', '').replace(' ', ',').split(',') if name]
        if preparing:
            return inspection.prepare()
        if not re.search(rf'^image +{re.escape(inspection.image)} ', run([CELL, 'list'])[1], re.M):
            raise CannotStart(f'There is no image {inspection.image}. Make it first: inspect.py prepare {product} {clone} {tag}')
        return inspection.everything(wanted)
    except (CannotStart, OSError, ValueError) as reason:
        print(f'inspect: {reason}', file=sys.stderr)
        return 2
    finally:
        if inspection:
            inspection.close()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
