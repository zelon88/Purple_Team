# TR-HRCloud3 Tool Register

**Product:** HRCloud3
**Repository:** https://github.com/zelon88/HRCloud3
**Owning chat:** the HRCloud3 product chat
**Last updated:** 2026-12-18

Registered under [SOP-007](../../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md). T-HRCLOUD3-001 to 005 were registered at commit `8509e30260a9616704eb33893600f8c0abafaac0`, HRCloud3 v1.1.2. v1.1.3 changes 001, 002 & 005, & adds 006 to 015, under [NCR-0010](../../RECORDS/NCR/NCR-0010.md) & [HOLD-0003](../../RECORDS/HOLDS/HOLD-0003.md). Those entries are at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3, whose tree, `31ad0a97e3930fb5eb1f7fb9ef72766df37b7848`, is the tree REL-HRCloud3-v1.1.3 inspected. Before the push they named the drop-in `HRCloud3-v1.1.3-dropin.tar`, SHA-256 `dfb7ecdee0c071ccd80733a307d6eb3237cae204c4d0972d76f231ae8f56d7e7`. 003 & 004 are the same at both. v1.1.4 changes 001, 005, 008 & 015, & adds 016 to 018. Until v1.1.4 is pushed, those entries name the v1.1.4 drop-in over `45847f0`, the merge of v1.1.3, `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, & each tool's blob in it, & each names its commit once it is pushed. Every other entry is byte for byte the same in v1.1.4.

Thirteen entries are HRCloud3's own: two suites, the suite runner, the browser check, its two runners, the page validation, the fault planter, its two declared lists & the upgrade test, &, from v1.1.4, test_apps, the suite of the App Core HRCloud3 brought to the Engine, & a third declared list, `v1.1.4.json`. From v1.1.4 one of canon's checkers differs too, `hrconvert2-check.sh`, which HRCloud3 changed, & has an entry of its own, T-HRCLOUD3-018. Four are canon's Engine suites that HRCloud3 changed, so they differ from canon v5.1.0, which HRCloud3 carries, & from canon v5.1.1: test_storage, test_encryption & test_userkeys, &, from v1.1.3, test_pages. Every other test, checker & harness under `Documentation/Build` is byte for byte canon v5.1.0's, & is canon's to register. The Tests README differs too, but it is a document, not a tool. Each suite makes its own fixtures as it runs, & the two fixtures are the planter's declared lists.

Every count & *Can fail* line below that names v1.1.3 was read on 2026-12-10 from a run on a `git -c tar.umask=022 archive` of `8509e30`, SHA-256 `a4be91168b8dc3d02718ab5c104d2bc96312e26177dbf8e9c955ae02a026eece`, with the drop-in unpacked over it, each suite by its own command below. The browser runs & the planter's run of `v1.1.3.json` were on that tree before Tests/README.txt's run record was written, which is the one file in which it differs from the drop-in named here. The suites, the checkers, the upgrade test & `planter-check.json` were run again on the drop-in itself, with the same results. Each fault an `F113-`, `C113-` or `P113-` name gives was planted by T-HRCLOUD3-012 into a copy of that tree, the tool run through its own runner, & the file put back as it was. Each fault's text is in `v1.1.3.json` or `planter-check.json`, so an Inspector plants the same fault & sees the same failure. The browser was Chrome for Testing 153.0.8010.12, driven by Playwright 1.63.0 for Python. Not run by the builder in Chrome for Testing 158.0.8127.107, which the Inspector for REL-HRCloud3-v1.1.3 used, because the builder's workspace cannot download it.

Every count & *Can fail* line below that names v1.1.4 was read on 2026-12-11 from a run on a `git -c tar.umask=022 archive` of `45847f0`, SHA-256 `b268ac5d873e85acb2fe07d2e0f6f179482bafb0d131ace1c4ee40adfef8df99`, with the drop-in unpacked over it, each suite by its own command below: the suites, the checkers, the upgrade test, `planter-check.json` & the whole of `v1.1.4.json`. The browser runs & the planter's run of `v1.1.3.json` were on the same archive with partial 11's drop-in over it, which differs from the drop-in named here in four files, none of which either reads: Tests/README.txt's run record, a line of the CHANGELOG, the end of one paragraph of ENGINE_RECONCILIATION_HRCLOUD3.txt & the paragraph after it, & F114-24, added to `v1.1.4.json`. Every suite, checker & the upgrade test gave the same results on both. Each fault an `F114-` or `C114-` name gives was planted by T-HRCLOUD3-012 into a copy of that tree, the tool run through its own runner, & the file put back as it was. Each fault's text is in `v1.1.4.json`. From v1.1.4 the browser check answers cloudCore.php through a server on its sandbox's loopback, which Chrome connects to, so PHP is handed the `Sec-Fetch-*` headers Chrome sends, which a route never sees. The browser was Chrome for Testing 153.0.8010.12, headless, driven by Playwright 1.63.0 for Python. Not run by the builder in Chrome for Testing 158, because the builder's workspace cannot download it.

**Calibrated on 2026-12-10.** The Inspector for [REL-HRCloud3-v1.1.3](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.3.md) calibrated all five suites under WI-003, in a scratch copy of the v1.1.3 drop-in over `8509e30`, each by its own command below, run whole. Each passed the tested tree, failed on a planted fault it exists to catch, & passed again with the file put back byte for byte, & each failure named its check & what it saw. T-HRCLOUD3-003 & 004 are this commit's byte for byte. T-HRCLOUD3-001, 002 & 005 were calibrated on v1.1.3's copies, which are not at a commit yet. Each entry's *Calibrated* line declares its fault, so another Inspector can plant the same one. Every calibration expires on 2028-01-01, under SOP-007 & MN-0006.

**Calibrated on 2026-12-11.** The Inspector for REL-HRCloud3-v1.1.3, re-inspecting its second delivery under WI-003 & [HOLD-0003](../../RECORDS/HOLDS/HOLD-0003.md), calibrated T-HRCLOUD3-006 to 015. The second delivery reached the Inspector as `HRCloud3-v1.1.3-complete.tar`, SHA-256 `aca1dd1e83f132a0ebb1ce1636cb9d9ce740ac5ade61a7f123764945b6a4c3c0`, & not as the drop-in named above, which the Inspector has not seen. Its tree is a `git -c tar.umask=022 archive` of `8509e30` with exactly 36 paths changed or added, & committed as it stands it is git tree `31ad0a97e3930fb5eb1f7fb9ef72766df37b7848`. Each entry's *Calibrated* line names the tool by its git blob, so the commit can be held to what was calibrated once v1.1.3 is pushed. Every run was on that tree or on a scratch copy of it, from the tree's root, as root, with Chrome for Testing 158.0.8127.107 driven by Playwright 1.63.0 for Python, vnu 20.6.30, PHP 8.3.6 & bubblewrap 0.9.0. Each fault an `F113-`, `C113-` or `P113-` name gives was planted by T-HRCLOUD3-012 from its declared list, & each was put back: the copy matched the tree file for file afterwards, & every tool then passed again in that copy. The one exception is F113-32's change in all six modes, which the Inspector made by hand in a scratch copy of its own, with the text `v1.1.3.json` gives it. The second delivery leaves T-HRCLOUD3-001 to 005 byte for byte as the first held them, so their calibrations of 2026-12-10 stand.

**Calibrated on 2026-12-11, for v1.1.4.** The Inspector for [REL-HRCloud3-v1.1.4](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.4.md) calibrated T-HRCLOUD3-001, 005, 008 & 015's v1.1.4 copies, & 016 to 018, under WI-003. The delivery reached the Inspector as `HRCloud3-v1.1.4-complete.tar`, SHA-256 `a626a5953af95edd204f62cf216a5496a32b7dca30adaceafa41390fb4ce838b`, & not as the drop-in named above, which the Inspector has not seen. Its tree is a `git -c tar.umask=022 archive` of `45847f0` with exactly the 82 files the drop-in is said to hold changed or added, & committed as it stands it is git tree `c0f9fba633178dc14d7f727aa194269b3172160c`. Every blob this register names for v1.1.4 is that tree's. Every run was on that tree or on a scratch copy of it, from the tree's root, as root, with Chrome for Testing 158.0.8127.107 in its new headless mode, driven by Playwright 1.63.0 for Python, vnu 20.6.30, PHP 8.3.6 & bubblewrap 0.9.0. Each fault an `F114-`, `C114-`, `F113-` or `C113-` name gives was planted by T-HRCLOUD3-012 from its declared list, & each `I114-` fault from a list of the Inspector's, which is not registered, so what an `I114-` fault showed is a reading beside the declared ones. Each was put back: the planter's copy matched the tree file for file afterwards, & every tool then passed again in that copy. T-HRCLOUD3-002 to 004, 006, 007 & 009 to 014 are the blobs calibrated for v1.1.3, so their calibrations stand.

## Summary

**Expiry, 2026-12-18.** By [MN-0006](../../MEETINGS/MN-0006.md), a calibration given on or after 1 November expires on 1 January of the year after next. Every calibration here was given in December 2026, so each expires on 2028-01-01.

| ID | Tool | Kind | Status | Expires |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCLOUD3-001 | `Documentation/Build/Tests/test_hrcloud3-cli.php` | Suite | CALIBRATED, v1.1.4's copy & v1.1.3's | 2028-01-01 |
| T-HRCLOUD3-002 | `Documentation/Build/Tests/test_administration-cli.php` | Suite | CALIBRATED, v1.1.3's copy | 2028-01-01 |
| T-HRCLOUD3-003 | `Documentation/Build/Tests/test_storage-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-004 | `Documentation/Build/Tests/test_encryption-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-005 | `Documentation/Build/Tests/test_userkeys-cli.php` | Suite | CALIBRATED, v1.1.4's copy & v1.1.3's | 2028-01-01 |
| T-HRCLOUD3-006 | `Documentation/Build/Tests/test_pages-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-007 | `Documentation/Build/Tests/run-suites.sh` | Harness | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-008 | `Documentation/Build/Browser/browsercheck.py`, with `browsercheck.sh` & `shownames.php` | Suite | CALIBRATED, v1.1.4's `browsercheck.py` & v1.1.3's | 2028-01-01 |
| T-HRCLOUD3-009 | `Documentation/Build/Browser/contained-out.sh` | Harness | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-010 | `Documentation/Build/Browser/run-browsers.sh` | Harness | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-011 | `Documentation/Build/Browser/validate-pages.sh` | Checker | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-012 | `Documentation/Build/Faults/plant.py` | Harness | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-013 | `Documentation/Build/Faults/v1.1.3.json` | Fixture | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-014 | `Documentation/Build/Faults/planter-check.json` | Fixture | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-015 | `Documentation/Build/Upgrade/upgrade-cli.php` | Suite | CALIBRATED, v1.1.4's copy & v1.1.3's | 2028-01-01 |
| T-HRCLOUD3-016 | `Documentation/Build/Tests/test_apps-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-017 | `Documentation/Build/Faults/v1.1.4.json` | Fixture | CALIBRATED | 2028-01-01 |
| T-HRCLOUD3-018 | `Documentation/Build/hrconvert2-check.sh`, HRCloud3's copy | Checker | CALIBRATED | 2028-01-01 |

Every suite reports the same way. It prints `FAIL  <label>  [<detail>]` for each check that fails, & ends with `<suite>: N checks, P passed, F failed.` It exits `0` only when every check passed, `1` when any failed, & `4` after `STOPPED.` & a reason when it could not run. Outside its runner, or anywhere it could write this machine, it stops before it runs anything. A fault run sets `HRP_STOP_AT_FIRST_FAILURE=1`, so the suite ends at its first `FAIL` line.

Every tool here needs a tree that no account but root can write, as a release unpacked by root is. The kernel's own check refuses to run anything from a tree a group or another account can write, so a checkout made with umask `002` is made `755` & `644` first.

## T-HRCLOUD3-001 `test_hrcloud3-cli.php`

- **Path:** `Documentation/Build/Tests/test_hrcloud3-cli.php`, in the v1.1.4 drop-in over `45847f0`, `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, as blob `4e310b3`. The commit is named here once v1.1.4 is pushed. HRCloud3's own, from v0.9.8, stamped v1.1.4. At commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3, it was stamped v1.1.3 & held 271 checks. Registered first at `8509e30`, where it held 263.
- **Owner:** the HRCloud3 product chat
- **Measures:** HRCloud3 installed & run end to end, as root, an administrator & a user would run it, from the command line & through its loader under php-cgi, at every encryption level & with compression. From v1.1.3, every page an account signs in to is drawn with the appearance it keeps. From v1.1.4, in its Part 16: the App Launcher's tile for Notes, the app page's frame & the policy that keeps its frames on this site, every page kept out of every frame & Notes's page not, the App Core's answers through the loader, & the Storage Core's write action, new & over, & what it refuses.
- **Run:** from the root of the HRCloud3 tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh php Documentation/Build/Tests/test_hrcloud3-cli.php`
- **Needs:**
  - root, bubblewrap (0.9.0 used), & `/DATA` & `/var/www/html` present for the runner to lay memory over;
  - PHP 8.1 or later (8.3.6 used), with its sodium, zlib, mbstring & posix extensions;
  - `php-cgi`, `runuser`, & a `www-data` account;
  - no network;
  - about a minute to run.

  From v1.1.3 it installs a copy of the tree without `.git` & `.github`, so a checkout's own folders are never published.
- **Checks:** 285 in v1.1.4's copy, reported as above. 271 in v1.1.3's.
- **Can fail:** with F114-18 planted, which takes away the policy that keeps every page out of every frame, it printed `FAIL  every page HRCloud3 draws is kept out of every frame, its own too, beside the Engine's policy, the App Launcher & the app page alike, & Notes's page is not` & exited `1`. F114-15 to F114-17 & F114-24 each made it print the `FAIL` line `v1.1.4.json` names. F114-24 is v1.1.3's F113-32, both of the Engine's framing headers taken out, which from v1.1.4 this suite catches & the browser check does not, as T-HRCLOUD3-008's *Limits* says. Before v1.1.4: with F113-10 planted, which leaves the appearance `adoptAuthenticationIdentity()` names empty, it printed `FAIL  every page she is signed in to is drawn with them, whatever its request carries` & exited `1`. Before v1.1.3, seen on 2026-12-06 on the v1.1.2 tree: with HRAI's three words for the Admin page taken out of `assistantPageWords()` in `cloudCore.php`, it printed `FAIL  HRAI opens the Admin page for alice, & never for bob` & exited `1`.
- **Twin:** none.
- **Limits:**
  - php-cgi stands in for Apache, so a web server's own configuration is not seen.
  - No browser runs, so no script, rendering or console error is seen. T-HRCLOUD3-008 sees those.
  - Mail goes to a stand-in.
  - It runs on one machine, with one PHP & no network.
  - It does not hold two promises of the write action: that a file locked to its user is never written over, & that a write over is held to the quota by how much more it takes. With either taken out, the Inspector's I114-02 & I114-03, it passed 285 of 285, & so did every other suite. [NCR-0023](../../RECORDS/NCR/NCR-0023.md).
- **At `8509e30`:** run from a `git -c tar.umask=022 archive` of `8509e30`, it fails 2 of 263 checks, `the installed copy publishes the loader & the interface's 16 files a browser fetches  [.github DATA UI cloudCore.php]` & `the installed copy's -v reports the installation & the hosted location as they are`, & exits `1`. The repository's `.github` folder is copied into the hosted location, & `-fp` keeps it there by canon's design. v1.1.3's copy installs the tree without `.git` & `.github`. Seen by the Inspector for REL-HRCloud3-v1.1.3 on 2026-12-10.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRCloud3-v1.1.3, on v1.1.3's copy, which is not at a commit yet & holds 271 checks. 271 passed on the tested tree. With `adoptAuthenticationIdentity()` naming no appearance, `'Appearance' => array());` in place of `'Appearance' => accountAppearance($accountRecord));`, which is v1.1.3's declared fault F113-10, 3 of 271 failed, the first `every page she is signed in to is drawn with them, whatever its request carries`, & it exited `1`. Put back, 271.
- **Calibrated:** 2026-12-11, by the Inspector for [REL-HRCloud3-v1.1.4](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.4.md), on v1.1.4's copy, blob `4e310b3`, which holds 285 checks. 285 passed on the tested tree, by its own command through T-HRCLOUD3-007. Through T-HRCLOUD3-012, F114-15 to F114-18 & F114-24 each failed the check `v1.1.4.json` names & exited `1`, F114-18 with `FAIL  every page HRCloud3 draws is kept out of every frame, its own too, beside the Engine's policy, the App Launcher & the app page alike, & Notes's page is not`, & so did v1.1.3's F113-10. Of the Inspector's own faults, I114-04, the app page sent no `frame-src 'self'`, failed `& is sent a policy that keeps its frames on this site, beside the one that keeps it out of another site's frame`, & I114-06, `frame-ancestors 'none'` sent in place of the Engine's policy & not beside it, failed `every page is sent with a policy that keeps it out of a frame of a page of another site, beside its opener policy, bob's Home & alice's Admin page alike`. Run again in the planter's copy once every fault was put back, 285.
- **Status:** CALIBRATED on 2026-12-11, for v1.1.4's copy, & on 2026-12-10, for v1.1.3's. Expires 2028-01-01.

## T-HRCLOUD3-002 `test_administration-cli.php`

- **Path:** `Documentation/Build/Tests/test_administration-cli.php`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. HRCloud3's own, from v1.1.2, stamped v5.1.0ur as the Engine's suite it is, & byte for byte as the first delivery held it. Registered first at `8509e30`, where it held 50 checks.
- **Owner:** the HRCloud3 product chat
- **Measures:** what the Engine gives an administrator's page & a user's own page, held to ABOUT_AUTHENTICATION.txt & ABOUT_LOGGING.txt:
  - the four account actions, the password each asks for again, & the order of their refusals;
  - every account described;
  - `--account`'s disable & enable ending sign ins;
  - the newest warnings & errors read back out of the log, past links, a FIFO & a file with two names;
  - from v1.1.3, the `appearance` action: what a choice may be, what an account keeps & refuses, the record's lock, & a write that fails.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_administration-cli.php`
- **Needs:** root, bubblewrap, & PHP 8.1 or later, with its sodium, mbstring & posix extensions. No network. It takes seconds.
- **Checks:** 60, reported as above.
- **Can fail:** with F113-07 planted, which has `setAccountAppearance()` write the record as it found it & tell the page its choice was saved, it printed `FAIL  a signed in page keeps a color with its key alone, & the account keeps it, & nothing else of it` & exited `1`. F113-01 to F113-08 each made it print the `FAIL` line `v1.1.3.json` names. Before v1.1.3, seen on 2026-12-06 on the v1.1.2 tree: with the guard in `checkSignInPassword()` turned off, the one that answers an account that is not an administrator's `admin-only` before any password is checked, it printed `FAIL  for administration, an account that is not an administrator's is answered admin-only whatever password it gave, which is never checked or counted, & each is a warning` & exited `1`.
- **Twin:** none.
- **Limits:**
  - It lifts the Engine's functions into one process, so no web request, page or script is seen. `test_hrcloud3-cli.php` drives those.
  - A race or a failed write happens only where a stand-in makes it happen.
  - It reads logfiles it writes, & not a live server's.
  - PHP frees a lock with the handle that holds it, so a release left out just before a function returns cannot be seen. P113-01 is that fault.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRCloud3-v1.1.3, on v1.1.3's copy, which is not at a commit yet & holds 60 checks. 60 passed on the tested tree. With `appearanceChoiceIsUsable()` taking dots & slashes, v1.1.3's F113-01, 4 of 60 failed, the first `an account keeps no choice where its record keeps none, keeps something that is no choice, or keeps no list of them`. With `($languageWasSent && !$languageIsUsable) or ` taken out of the appearance action, F113-05, 5 of 60 failed, the first `a page that sends no choice, or one that is not a choice beside one that is, is appearance-invalid, & nothing of either is kept`. Each exited `1`, & put back, 60.
- **Status:** CALIBRATED on 2026-12-10, for v1.1.3's copy. Expires 2028-01-01.

## T-HRCLOUD3-003 `test_storage-cli.php`

- **Path:** `Documentation/Build/Tests/test_storage-cli.php`, at commit `8509e30260a9616704eb33893600f8c0abafaac0`. Canon's suite, changed by HRCloud3 v1.1.1 for compression, in its Part 18.
- **Owner:** the HRCloud3 product chat, for this copy
- **Measures:** the Storage Core, held to ABOUT_STORAGE.txt & ABOUT_ENCRYPTION.txt: libraries, spaces, the trash & the quota, every encryption level & each user's choice of it, sealed names, rules, &, from v1.1.1, compression.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_storage-cli.php`
- **Needs:** root, bubblewrap, & PHP 8.1 or later, with its sodium, zlib & posix extensions. No network. It takes seconds.
- **Checks:** 255, reported as above.
- **Can fail:** seen on 2026-12-05 on the v1.1.1 tree. The suite & the Storage Core are unchanged at this commit. With the refusal in `readLibraryCompression()` turned off, the one that refuses compression to a library that never encrypts, it printed `FAIL  a library's Compression is off, on or offered, offered by a personal library alone, & only where its files are encrypted, & one that cannot be used compresses nothing & is a warning` & exited `1`.
- **Twin:** none.
- **Limits:**
  - An upload or a download needs a web request, so those belong to `test_hrcloud3-cli.php`.
  - It reads compressed files with the Encryption Core's own readers. `test_encryption-cli.php` holds those to the format.
  - Its filesystems are memory, so no NAS & no other filesystem is seen.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRCloud3-v1.1.3, where this tool & the Storage Core are this commit's byte for byte. 255 passed on the tested tree. With the refusal its *Can fail* line names turned off, `< 1` made `< 0` in `readLibraryCompression()`'s test of `storageLevelRank()`, 1 of 255 failed, `a library's Compression is off, on or offered, offered by a personal library alone, & only where its files are encrypted, & one that cannot be used compresses nothing & is a warning`, & it exited `1`. Put back, 255.
- **Status:** CALIBRATED on 2026-12-10. Expires 2028-01-01.

## T-HRCLOUD3-004 `test_encryption-cli.php`

- **Path:** `Documentation/Build/Tests/test_encryption-cli.php`, at commit `8509e30260a9616704eb33893600f8c0abafaac0`. Canon's suite, changed by HRCloud3 v1.1.1 for the compressed format, in its Part 14.
- **Owner:** the HRCloud3 product chat, for this copy
- **Measures:** the Encryption Core, held to ABOUT_ENCRYPTION.txt. It covers:
  - the HRPCrypt format at both versions, with every file the core writes read back by a reader of the suite's own, written from the document alone;
  - damaged, cut & spliced files;
  - the data key;
  - users' keys & recovery keys;
  - sealed names.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_encryption-cli.php`
- **Needs:** root, bubblewrap, & PHP 8.1 or later, with its sodium, zlib & posix extensions. No network. It takes seconds.
- **Checks:** 115, reported as above.
- **Can fail:** seen on 2026-12-05 on the v1.1.1 tree. The suite & the Encryption Core are unchanged at this commit. With `writeEncryptedStream()` trying every eighth chunk, not every sixteenth, after four chunks in a row that do not shrink, it printed `FAIL  after four chunks in a row that do not shrink only every sixteenth is tried, & once one shrinks each is tried again, so text after noise still shrinks` & exited `1`.
- **Twin:** none.
- **Limits:**
  - It shows that the core uses its ciphers as the format says, not that the ciphers are strong, which is sodium's part.
  - Timing & other side channels are not measured.
  - It runs with one sodium & one zlib.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRCloud3-v1.1.3, where this tool & the Encryption Core are this commit's byte for byte. 115 passed on the tested tree. With the fault its *Can fail* line names, `$chunkIndex % 16` made `$chunkIndex % 8` in `writeEncryptedStream()`, 1 of 115 failed, `after four chunks in a row that do not shrink only every sixteenth is tried, & once one shrinks each is tried again, so text after noise still shrinks`, & it exited `1`. Put back, 115.
- **Status:** CALIBRATED on 2026-12-10. Expires 2028-01-01.

## T-HRCLOUD3-005 `test_userkeys-cli.php`

- **Path:** `Documentation/Build/Tests/test_userkeys-cli.php`, in the v1.1.4 drop-in over `45847f0`, `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, as blob `c22974f`. The commit is named here once v1.1.4 is pushed. From v1.1.4 it is canon v5.1.4's suite, with its Parts 11 & 12, changed by HRCloud3 only where it lifts the four functions v1.1.3's `appearance` action added, as v1.1.3's copy did. Stamped v5.1.4ur. At commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3, it was canon v5.1.0's, changed by HRCloud3 v1.1.2 & v1.1.3, stamped v5.1.0ur. Registered first at `8509e30`.
- **Owner:** the HRCloud3 product chat, for this copy
- **Measures:** each user's own encryption keys, as the Authentication Core keeps them, with every key it is handed opened again with sodium alone:
  - given at sign in, kept through each exchange of the key, & wrapped again by a new password;
  - locked by a reset & unlocked by a recovery key;
  - `--Recovery Keys--`;
  - the terms of service & the privacy policy a user agrees to;
  - from v1.1.4, canon's Parts 11 & 12: an account disabled & enabled ends every sign in it had, & the framing policy every page is sent.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_userkeys-cli.php`
- **Needs:** root, bubblewrap, & PHP 8.1 or later, with its sodium extension. No network. It takes about 15 seconds.
- **Checks:** 65 in v1.1.4's copy, reported as above. 60 in v1.1.3's.
- **Can fail:** with F114-04 planted, which has `sendFramingPolicy()` send no `X-Frame-Options`, it printed `FAIL  a page is sent Content-Security-Policy frame-ancestors 'self' & X-Frame-Options SAMEORIGIN, & then its opener policy, & nothing more` & exited `1`. F114-01 & F114-03 each made it print the `FAIL` line `v1.1.4.json` names, & with the control C114-01 it passed 65 of 65. Before v1.1.4: with F113-15 planted, which takes `required` out of the values `readRecoveryKeySetting()` accepts for `--Recovery Keys--`, it printed `FAIL  --Recovery Keys-- is read as offered, required or forbidden, & anything else is offered, with one warning in a process, & -v says which` & exited `1`. The same fault was seen first on 2026-12-03, on the v1.0.4 tree.
- **Twin:** none.
- **Limits:**
  - A stand-in takes the Storage Core's place.
  - No page & no mail server is seen.
  - Everything runs in one process.
  - Like canon's copy, T-HRPROPRIETARY-028, it does not hold `--account --password` ending every sign in made with the old password. With the Generation increment taken out of `changeAccountByAdministrator()`'s password branch in v1.1.3, it passed 60 of 60, & so did test_administration, & test_hrcloud3 271 of 271. NCR-0014.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRCloud3-v1.1.3, on v1.1.3's copy, which is not at a commit yet, lifts v1.1.3's four new functions & holds 60 checks. 60 passed on the tested tree. With `required` taken out of the values `readRecoveryKeySetting()` accepts, the fault its *Can fail* line names & v1.1.3's F113-15, 1 of 60 failed, `--Recovery Keys-- is read as offered, required or forbidden, & anything else is offered, with one warning in a process, & -v says which`, & it exited `1`. Put back, 60.
- **Calibrated:** 2026-12-11, by the Inspector for [REL-HRCloud3-v1.1.4](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.4.md), on v1.1.4's copy, blob `c22974f`, which holds 65 checks. 65 passed on the tested tree. Through T-HRCLOUD3-012, F114-01, F114-03 & F114-04 each failed the check `v1.1.4.json` names & exited `1`, F114-04 with `FAIL  a page is sent Content-Security-Policy frame-ancestors 'self' & X-Frame-Options SAMEORIGIN, & then its opener policy, & nothing more`, & so did v1.1.3's F113-15. With the control C114-01 it passed 65. Run again in the planter's copy once every fault was put back, 65. NCR-0014's fault, the password branch's Generation increment taken out, still passes it, 65 of 65, & test_administration 60 & test_hrcloud3 285, as its *Limits* say.
- **Status:** CALIBRATED on 2026-12-11, for v1.1.4's copy, & on 2026-12-10, for v1.1.3's. Expires 2028-01-01.

## T-HRCLOUD3-006 `test_pages-cli.php`

- **Path:** `Documentation/Build/Tests/test_pages-cli.php`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. Canon's suite, changed by HRCloud3 v1.1.3 for the appearance each account keeps, in its Part 9, stamped v5.1.0ur, & byte for byte as the first delivery held it. Until v1.1.3 HRCloud3 carried canon's copy, which T-HRPROPRIETARY-025 registers.
- **Owner:** the HRCloud3 product chat, for this copy
- **Measures:** the Page Core, held to ABOUT_PAGES.txt: the interface, the language & the color each page is drawn with, the ladder each climbs from the request's choice to the administrator's default, inheritance from the base interface & version pins, &, from v1.1.3, the choices a signed in account keeps, which stand on the request's rung where they are offered.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_pages-cli.php`
- **Needs:** root, bubblewrap, & PHP 8.1 or later. No network. It takes a second.
- **Checks:** 67, reported as above.
- **Can fail:** with F113-11 planted, which has `preparePages()` pass over the interface an account keeps for the request's, it printed `FAIL  each choice the account keeps is drawn with, in place of the request's` & exited `1`. F113-12 to F113-14 each made it print the `FAIL` line `v1.1.3.json` names. With the control C113-01 planted, a changed comment, it passed 67 of 67 & exited `0`.
- **Twin:** none.
- **Limits:**
  - It builds pages from interfaces it writes itself, not from HRCloud3's own, which `test_hrcloud3-cli.php` & T-HRCLOUD3-008 draw.
  - It names the signed in account as the Authentication Core would, through `$SignedInAccount`, & runs no sign in.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this tool is blob `7aaf4c1`, byte for byte as the first delivery held it. 67 passed on the tested tree, by its own command. With F113-11 planted, which has `preparePages()` pass over the interface an account keeps, it printed `FAIL  each choice the account keeps is drawn with, in place of the request's` & exited `1`, & F113-12 to F113-14 each failed the check `v1.1.3.json` names, each run by T-HRCLOUD3-007 as the planter runs it. With the control C113-01 it passed 67. Run again in the planter's copy once every fault was put back, 67. On 2026-12-10 F113-11, planted by hand, failed 3 of 67, as REL-HRCloud3-v1.1.3 records.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-007 `run-suites.sh`

- **Path:** `Documentation/Build/Tests/run-suites.sh`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. HRCloud3's own, from v1.1.3, & byte for byte as the first delivery held it.
- **Owner:** the HRCloud3 product chat
- **Measures:** nothing by itself. It runs the suites named, or every suite in its folder but `test_starter-cli.php`, each in the runner it needs, for at most 40 minutes each: `test_install-cli.php` & `test_hrcloud3-cli.php` in `contained-install.sh`, & every other in `contained.sh`.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/run-suites.sh <results folder> [suite ...]`, where a suite is named as its file is without `test_` & `-cli.php`.
- **Needs:** what each suite it runs needs, & a results folder that exists.
- **Checks:** none of its own. It writes each suite's output into `<results>/<suite>.log`, & a line into `<results>/summary.txt` naming the suite, its exit status, its seconds & its last line, then `DONE`. It exits `0` only where every suite did, `1` where any did not, a suite named that is not there among them, `64` where it is not run from a tree's root, & `66` where the results folder is not a folder. With no suite named it ran all twenty, 2,399 checks, with each suite's count as its own command gives it.
- **Can fail:** every suite fault in `v1.1.3.json` was run through it. With F113-01 planted, its summary read `administration exit=1` & it exited `1`. With the control C113-01 planted, it read `pages exit=0 seconds=1 test_pages: 67 checks, 67 passed, 0 failed.` & it exited `0`.
- **Twin:** none. Each suite can be run alone, by the command its own entry gives.
- **Limits:**
  - It does not run `test_starter-cli.php`, which needs the kit's Starter.
  - A suite stopped after 40 minutes reports exit `124`.
  - A suite that ended at its first failure leaves no count on its summary line. Its log holds the `FAIL` line.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this tool is blob `e40f9b8`, byte for byte as the first delivery held it. With no suite named it ran all twenty, 2,399 checks, each `exit=0` with its own command's count, & exited `0`. Through T-HRCLOUD3-012, with F113-01 planted, its summary read `administration exit=1` & it exited `1`, & every other suite fault in `v1.1.3.json` ended it with `1`. With C113-01 it read `pages exit=0 seconds=0 test_pages: 67 checks, 67 passed, 0 failed.` & exited `0`. It refused, running nothing, with no results folder named, `64`, from outside a tree's root, `64`, & with a results folder that is not one, `66`. A suite named that is not there was summarized `nosuch exit=66 seconds=0 there is no such suite`, & it exited `1`. Run again in the planter's copy once every fault was put back, all twenty passed & it exited `0`.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-008 The browser check, `browsercheck.py`, with `browsercheck.sh` & `shownames.php`

- **Path:** `Documentation/Build/Browser/browsercheck.py`, in the v1.1.4 drop-in over `45847f0`, `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, as blob `b6ede11`. The commit is named here once v1.1.4 is pushed. `browsercheck.sh` & `shownames.php` are byte for byte as at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3, blobs `6ab6504` & `0953513`. HRCloud3's own, from v0.9.9, & in the repository from v1.1.3. `browsercheck.py` changed in v1.1.3's second delivery, & again in v1.1.4, as its *Measures* line says.
- **Owner:** the HRCloud3 product chat
- **Measures:** HRCloud3 installed & driven in headless Chrome as a user & an administrator would drive it: signing in & out, Settings, with every setting saved as it changes & a level changed through its dialog, Files at the level the mode names, rules, the Admin page, a frame of another site refused, & what each step leaves on the disk, with every sealed name opened by `shownames.php` with sodium alone. Every request is answered by php-cgi as the web server account, & a request for any other site is refused, & is a problem. From v1.1.4 a request for cloudCore.php is let go on from the route to a server the check runs on the sandbox's loopback, which Chrome connects to as it would Apache, so PHP is handed the `Sec-Fetch-*` headers Chrome sends, which Chrome adds after a route sees a request, & every header PHP sends twice is sent twice. From v1.1.4 it opens Notes from the App Launcher, keeps, reads back, renames & deletes a note, has the page ask before it is left while a note is not kept, & has Notes's frame ask what the page must refuse & try to leave for another site. It holds the page as a key trade does while it signs out & while it unlocks, & answers a listing late, to see that each waits or draws what it should. Every console message, page error, failed request & answer of 400 or more is a problem. From the second delivery a frame of another site is judged refused by what the browser reports of the refusal, the sign in page's response blocked as `net::ERR_BLOCKED_BY_RESPONSE` & a console line naming `frame-ancestors` or `X-Frame-Options`, never by how the browser names or addresses the frame.
- **Run:** from the root of the tree under test, as root, through its runner: `sudo bash Documentation/Build/Browser/run-browsers.sh <results folder> [mode ...]`, where a mode is `none`, `install`, `user`, `choice`, `compress` or `mark`. `browsercheck.sh`'s header gives the command for one mode by hand.
- **Needs:**
  - root, bubblewrap (0.9.0 used), & `/DATA` & `/var/www/html` present for the runner to lay memory over;
  - PHP 8.1 or later (8.3.6 used), with its sodium, zlib, mbstring & posix extensions, `php-cgi`, `runuser` & a `www-data` account;
  - Python 3 (3.13 used) with Playwright (1.63.0 used);
  - Chrome or Chromium, named by `HRC3_CHROME` where it is set, & otherwise `/usr/bin/google-chrome`. Run with: Chrome for Testing 153.0.8010.12, driven by Playwright 1.63.0 for Python. Not run by the builder in Chrome for Testing 158.0.8127.107, which the Inspector for REL-HRCloud3-v1.1.3 used, because the builder's workspace cannot download it.
  - no network;
  - about two minutes a mode.
- **Checks:** in v1.1.4's copy, none 238, install 242, user 271, choice 300, compress 254 & mark 238, & the found steps of install & user passed four times more each. In v1.1.3's: none 206, install 212, user 240, choice 270, compress 224 & mark 206. It prints `ok` & each check, & each problem as a line naming its kind, its step & what was wrong, of which `FAILED` is a check that did not hold. From the second delivery it names the browser's version & where it was run from just before its count, as `browser 153.0.8010.12, run from /usr/bin/google-chrome`, & `browsercheck.json` keeps both. It ends `N check(s) passed, M problem(s).` & exits `0` only where there was no problem.
- **Can fail:** in Chrome for Testing 153.0.8010.12, headless, driven by Playwright 1.63.0 for Python:
  - in v1.1.4's copy, with F114-22 planted, which has the Files page draw the trash's answer whenever it comes, it printed `FAILED  files-crossed  an answer to a listing the page has since replaced is not drawn, so the trash answered late leaves the files drawn: [["Holiday", "<i>x.txt"], []]`, padded into columns, in mode `none`, & exited `1`;
  - in v1.1.4's copy, F114-14, F114-19 & F114-21 each made it print the `FAILED` line `v1.1.4.json` names in mode `none`, & F114-23 in mode `user`;
  - in v1.1.4's copy, F113-32, both of the Engine's framing headers taken out, no longer fails it: every page HRCloud3 draws is sent `frame-ancestors 'none'` as well, so the framing step still sees the sign in page refused, as it should. T-HRCLOUD3-001 catches that fault, as F114-24. What follows was seen in v1.1.3's copy;
  - with F113-32 planted, both headers taken out of `sendFramingPolicy()`, it printed `FAILED  framed  a page of another site that holds the sign in page in a frame is refused it, as the browser reports: nothing`, padded into columns, & `205 check(s) passed, 1 problem(s).` in mode `none`, & exited `1`. Also seen, by a list in the builder's workspace that is not registered: the same fault planted once in each of the six modes, each mode printed that line as its one problem, & passed every other check. Without the fault, each mode passed whole, its framing step reading the blocked response & the console's `frame-ancestors` line;
  - with F113-31 planted, a submit the browser names no button for confirming a change of level, it printed `FAILED  choice-cancel  a submit whose button the browser does not name closes the dialog as cancel, & sends nothing: [true, "confirm", 1]` in mode `choice` & exited `1`;
  - F113-20 to F113-28 each made it print the `FAILED` line `v1.1.3.json` names, in the mode it names;
  - with the control C113-02 planted, a changed comment, it passed 206 checks with no problem.
- **Twin:** none.
- **Limits:**
  - One browser engine, Chromium. Firefox & Safari are not run.
  - What a browser reports can change between its versions, as the first delivery's framing step showed. Its line naming the browser is what ties a run to one version.
  - php-cgi stands in for Apache, & from v1.1.4 Python's own HTTP server stands in for Apache's handing of each request to it.
  - It reads what a screen reader would be told from the page, & runs no screen reader.
  - A step's timing is the machine's, so a race narrower than a step is not seen.
  - Its found steps, in modes install & user, reload the Files page. A reload first draws the sign in page, which trades the key & loads again signed in, & each step waits for that first page's `load` & then reads `document.getElementById('hrc3FilesNote').textContent` with no guard, though only the Files page holds that element. Where the read comes before the first page moves on, it throws `Cannot read properties of null (reading 'textContent')`, which the check prints as a `pageerror` line, & in install also as an `exception` line that ends the run. The error is the check's own, not the page's. Seen by the Inspector on 2026-12-11 in both modes, in one run of three with F113-32's change, & in none of four with the tree as delivered. REL-HRCloud3-v1.1.3, finding 13. From v1.1.4 each found step waits for the Files page's title & its note before it reads the note, & in Chrome for Testing 158 none raced in three runs of mode install & five of mode user. REL-HRCloud3-v1.1.4.
  - It judges that a frame was refused, & not which header refused it. With either header alone the framing step passed. The header checks of T-HRCLOUD3-001 & 002 each failed with either alone, & hold both. From v1.1.4 every page HRCloud3 draws is also sent `frame-ancestors 'none'`, so with both of the Engine's headers taken out, F113-32's fault, the step still passes, as it should. T-HRCLOUD3-001 catches that fault, as `v1.1.4.json`'s F114-24.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, in Chrome for Testing 158.0.8127.107 driven by Playwright 1.63.0 for Python. `browsercheck.py` is blob `0a87d8d`, changed in the second delivery, & `browsercheck.sh` & `shownames.php` are blobs `6ab6504` & `0953513`, byte for byte as the first delivery held them. Run by T-HRCLOUD3-010 on the tested tree, it passed every mode whole, none 206, install 212, user 240, choice 270, compress 224 & mark 206, & each run printed `browser 158.0.8127.107, run from /usr/bin/google-chrome`. Its framing step read the sign in page's `net::ERR_BLOCKED_BY_RESPONSE` & the console's `frame-ancestors` line, & the new check of the level dialog read `[true, "cancel", 0]`. With both headers taken out of `sendFramingPolicy()`, F113-32's change, every mode printed `FAILED  framed  a page of another site that holds the sign in page in a frame is refused it, as the browser reports: nothing` & exited `1`. That was each mode's only problem, but that in one of the three runs of install & user each also met the race in its *Limits*. Through T-HRCLOUD3-012, F113-31 failed the dialog's check, `[true, "confirm", 1]`, F113-32 the framing step, & F113-20 to F113-28 each the check `v1.1.3.json` names, & with the control C113-02 it passed 206. Run again in the planter's copy once every fault was put back, modes none & choice passed whole, 206 & 270.
- **Calibrated:** 2026-12-11, by the Inspector for [REL-HRCloud3-v1.1.4](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.4.md), on v1.1.4's `browsercheck.py`, blob `b6ede11`, with `browsercheck.sh` & `shownames.php`, blobs `6ab6504` & `0953513`, in Chrome for Testing 158.0.8127.107 in its new headless mode, driven by Playwright 1.63.0 for Python, a major version past the 153 its *Can fail* lines name. Run by T-HRCLOUD3-010 on the tested tree it passed every mode whole, none 238, install 242, user 271, choice 300, compress 254 & mark 238, & each run printed `browser 158.0.8127.107, run from /usr/bin/google-chrome`. Through T-HRCLOUD3-012, F114-14, F114-19, F114-21 & F114-22 each failed the check `v1.1.4.json` names in mode none, F114-21 with `FAILED  signout  signing out waits while a trade of its key is under way, & sends nothing`, & F114-23 in mode user, & v1.1.3's F113-20 to F113-28 & F113-31 each failed theirs in their modes. With the control C113-02 it passed 238. With F113-32 it passed 238 as well, as v1.1.4 expects, its framing step reading the blocked response & one console line, naming `frame-ancestors 'none'`. Of the Inspector's own faults, I114-04, the app page sent no `frame-src 'self'`, failed `apps-escape  Notes cannot send its frame to another site, because the app page keeps its frames on this site` in mode none, & I114-05, v1.1.3's `signOut()` word for word, failed the sign out step there. The found steps passed in three runs of mode install & five of mode user, & none printed a `pageerror` or an `exception` line. Run again in the planter's copy once every fault was put back, modes none & user passed whole, 238 & 271.
- **Status:** CALIBRATED on 2026-12-11, for v1.1.4's `browsercheck.py`, in Chrome for Testing 158.0.8127.107, & on 2026-12-11, for v1.1.3's. Expires 2028-01-01.

## T-HRCLOUD3-009 `contained-out.sh`

- **Path:** `Documentation/Build/Browser/contained-out.sh`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. HRCloud3's own, from v1.1.3, & byte for byte as the first delivery held it.
- **Owner:** the HRCloud3 product chat
- **Measures:** nothing by itself. It is canon's `contained-install.sh`, line for line, with one folder of this machine, which `HRC3_OUT` names, bound writable at `/mnt/out` inside, so what the browser check saw stays once the sandbox is gone.
- **Run:** as root, from the root of the tree under test: `sudo HRC3_OUT=<new, empty folder> bash Documentation/Build/Browser/contained-out.sh COMMAND [ARGUMENT ...]`
- **Needs:** root, bubblewrap (0.9.0 used), & `/DATA` & `/var/www/html` present on the machine as folders. It holds no `rm`, `rmdir`, `unlink` or `mv`, & makes no folder on the machine. The browser it runs is what the browser check's entry names: Chrome for Testing 153.0.8010.12, driven by Playwright 1.63.0 for Python.
- **Checks:** none. It exits `64` without root or a command, `66` when `/DATA` or `/var/www/html` is not a folder, or when `HRC3_OUT` names no folder, a link, `/` or a folder of the system, `69` without bubblewrap, `70` when a step inside fails, & otherwise with the command's own status.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - It does not prove itself. The browser check looks at where it is before it runs anything.
  - Whatever the command writes into `HRC3_OUT` stays, so it must be a folder of its own.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this tool is blob `5c14d5e`, byte for byte as the first delivery held it. Every browser run of this re-inspection ran in it, & a command's own status passed through: `bash -c 'exit 3'` exited `3`. It refused, running nothing: with no command, `64`; not as root, `64`; with no bubblewrap on PATH, `69`; & with `HRC3_OUT` unset, naming a file, naming a link to a folder, naming `/`, `/tmp` or `/var/www`, or naming `/etc` by way of `..`, `66` each. Inside, a write to `/mnt/out` stayed on the machine, writes to `/DATA`, `/var/www/html` & `/tmp` were taken in memory & did not reach the machine's own, writes to `/etc`, the tree & the folder above it failed with `Read-only file system`, & there was no network. Its `66` where `/DATA` or `/var/www/html` is not a folder, & its `70` where a first step inside fails, were not provoked here.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-010 `run-browsers.sh`

- **Path:** `Documentation/Build/Browser/run-browsers.sh`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. HRCloud3's own, from v1.1.3, & byte for byte as the first delivery held it.
- **Owner:** the HRCloud3 product chat
- **Measures:** nothing by itself. It runs the browser check once for each mode named, or all six, each in `contained-out.sh` for at most 30 minutes.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Browser/run-browsers.sh <results folder> [mode ...]`
- **Needs:** what T-HRCLOUD3-008 needs, & a results folder that exists. Each mode's folder, `<results>/browser-<mode>/`, must be new or empty. The browser was Chrome for Testing 153.0.8010.12, driven by Playwright 1.63.0 for Python. Not run by the builder in Chrome for Testing 158.0.8127.107, which the Inspector for REL-HRCloud3-v1.1.3 used, because the builder's workspace cannot download it.
- **Checks:** none of its own. It writes each mode's output into `<results>/browser-<mode>.txt`, what each saw into `<results>/browser-<mode>/`, & a line into `<results>/browsers.txt` naming the mode, its exit status & its count of checks, then `DONE`. It exits `0` only where every mode did, `1` where any did not, a mode it does not know & a mode folder that is not empty among them, `64` where it is not run from a tree's root, & `66` where the results folder is not a folder.
- **Can fail:** every browser fault in `v1.1.3.json` was run through it. With F113-32 planted, `browsers.txt` read `none exit=1 205 check(s) passed, 1 problem(s).` & it exited `1`. With the control C113-02 planted, it read `none exit=0 206 check(s) passed, 0 problem(s).` & it exited `0`.
- **Twin:** none.
- **Limits:** as T-HRCLOUD3-008's.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this tool is blob `ca76631`, byte for byte as the first delivery held it. On the tested tree `browsers.txt` read each of the six modes `exit=0` with its count, & it exited `0`. With both framing headers taken out of `sendFramingPolicy()` it read each mode `exit=1`, mode none `none exit=1 205 check(s) passed, 1 problem(s).`, & exited `1`. Through T-HRCLOUD3-012 every browser fault in `v1.1.3.json` ended it with `1`, & C113-02 with `0`. It refused, running no browser: with no results folder named, `64`; from outside a tree's root, `64`; & with a results folder that is not one, `66`. It ran nothing & exited `1` for a mode it does not know, & for a mode whose folder already held a file. Run again in the planter's copy once every fault was put back, modes none & choice, `0`.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-011 `validate-pages.sh`

- **Path:** `Documentation/Build/Browser/validate-pages.sh`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. HRCloud3's own, from v1.1.3, & byte for byte as the first delivery held it.
- **Owner:** the HRCloud3 product chat
- **Measures:** every page the browser check saved, as the server sent it & as the browser held it once its script had drawn it, validated against the HTML standard by vnu, the Nu Html Checker, errors alone.
- **Run:** from the root of the tree, after T-HRCLOUD3-010: `bash Documentation/Build/Browser/validate-pages.sh <results folder>`
- **Needs:** Java 11 or later (21 used), & `vnu.jar`, named by `HRC3_VNU`, or the copy the `vnujar` package for Python installs (vnu 20.6.30 used). No root & no network. The pages it read were saved by Chrome for Testing 153.0.8010.12, driven by Playwright 1.63.0 for Python.
- **Checks:** one for each page it reads, 308 over the six modes. It writes what vnu said into `<results>/vnu.txt`, with how many pages it read, & exits `0` only where vnu found no error, `1` where it found one, & `66` where there is no page to validate.
- **Can fail:** with F113-30 planted, which draws a `div` inside the settings page's Show it now button, vnu reported `error: Element “div” not allowed as child of element “button” in this context.` for `browser-none/08-settings.html` & it exited `1`.
- **Twin:** none.
- **Limits:**
  - Warnings are not reported.
  - It validates the pages one run of the browser check saved, so a page no mode draws is not seen.
  - vnu 20.6.30 holds a page to the HTML standard as it was in 2020.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this tool is blob `46fa9a8`, byte for byte as the first delivery held it, with vnu 20.6.30 & Java 21. Over the 308 pages the six passing modes saved, it printed `vnu read 308 page(s), & exited 0.` & exited `0`. Through T-HRCLOUD3-012, with F113-30 planted, vnu reported `error: Element “div” not allowed as child of element “button” in this context.` for each of the seven settings pages mode none saved, the first `08-settings.html`, & it exited `1`. It refused with no folder named, `64`, with a folder that holds no saved page, `66`, & with `HRC3_VNU` naming no file, `69`, which its *Checks* line does not name. Over the pages modes none & choice saved in the planter's copy once every fault was put back, no error, & `0`.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-012 `plant.py`, the fault planter

- **Path:** `Documentation/Build/Faults/plant.py`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. HRCloud3's own, from v1.0.2, in the repository from v1.1.3, & byte for byte as the first delivery held it.
- **Owner:** the HRCloud3 product chat
- **Measures:** whether each tool catches the faults a declared list says it must. It plants each fault into a copy of the tree, one at a time, runs the tool that must catch it through that tool's own runner, & writes the file back, held to the fingerprint it had before. It is the calibration standard for every other tool here.
- **Run:** as root, on a copy of the tree, never the tree a person works in, with a new, empty results folder: `sudo python3 -I -B Documentation/Build/Faults/plant.py <copy of the tree> <declared list> <results folder> [fault id ...]`. The upgrade fault needs `HRC3_OLD_TREE` to name the v1.1.2 tree.
- **Needs:** Python 3, & what each tool it runs needs. Its browser faults ran in Chrome for Testing 153.0.8010.12, driven by Playwright 1.63.0 for Python. Not run by the builder in Chrome for Testing 158.0.8127.107, which the Inspector for REL-HRCloud3-v1.1.3 used, because the builder's workspace cannot download it.
- **Checks:** one verdict per fault: `KILLED` where the check the list names failed, `KILLED ELSEWHERE` where the tool failed & that check did not, `SURVIVED` where the tool passed, `NOT PLANTED` where the file does not hold the text exactly once, &, for a control, `SURVIVED` as it should, or `CAUGHT`. It ends with a summary, written to `<results>/summary.txt` too, & exits `0` only where every fault was `KILLED` & every control `SURVIVED`, `1` where any was not, & `64` where it could not begin. It writes what each tool said into the results folder, & each fault into the copy of the tree it is handed, which it writes back.
- **Can fail:** with `planter-check.json`, T-HRCLOUD3-014, it printed `SURVIVED` for P113-01, `KILLED ELSEWHERE` for P113-02, `CAUGHT` for P113-03, `NOT PLANTED` for P113-04 & `KILLED` for P113-05, then `5 declared, 4 planted. 1 as declared: 1 killed by the check named, 0 controls survived. 4 not as declared.`, & exited `1`. With `v1.1.3.json` it printed `29 declared, 29 planted. 29 as declared: 27 killed by the check named, 2 controls survived. 0 not as declared.` & exited `0`. Each time the copy it planted in matched the tree afterwards, file for file.
- **Twin:** none.
- **Limits:**
  - A fault whose text is not in its file exactly once is `NOT PLANTED`, & is never planted anywhere else.
  - It judges by the words of the check a list names, so a list's words must match the tool's.
  - Its first run, on a draft of v1.1.3, found one fault of its own, the suite `pages` read as the page validation `pages:<mode>`, & writing `planter-check.json` found another, a fault it could not plant counted as planted. Both were fixed before the first delivery.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this tool is blob `828ec9b`, byte for byte as the first delivery held it, in Chrome for Testing 158.0.8127.107. With T-HRCLOUD3-014 it printed `SURVIVED` for P113-01, `KILLED ELSEWHERE` for P113-02, `CAUGHT` for P113-03, `NOT PLANTED` for P113-04 & `KILLED` for P113-05, then `5 declared, 4 planted. 1 as declared: 1 killed by the check named, 0 controls survived. 4 not as declared.`, & exited `1`, as each fault's `Why` says it must. With T-HRCLOUD3-013 it printed `29 declared, 29 planted. 29 as declared: 27 killed by the check named, 2 controls survived. 0 not as declared.` & exited `0`. Each time the copy it planted in matched the tree file for file afterwards. It stopped with `STOPPED.` & `64`, planting nothing, with too few arguments, not as root, on a folder that is not an HRCloud3 tree, with a results folder that already held a file, & with a list that names one fault twice.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-013 `v1.1.3.json`

- **Path:** `Documentation/Build/Faults/v1.1.3.json`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. HRCloud3's own, from v1.1.3. The second delivery adds F113-31 & F113-32 to the first delivery's list.
- **Owner:** the HRCloud3 product chat
- **Measures:** nothing by itself. It declares the faults v1.1.3's tools were calibrated with, & the tool & check that must catch each: 27 faults & 2 controls. F113-01 to F113-08 are for test_administration, F113-10 for test_hrcloud3, F113-11 to F113-14 for test_pages, F113-15 for test_userkeys, F113-20 to F113-28 & F113-31 for the browser check, in the settings page's script, F113-29 for the upgrade test, F113-30 for vnu, & F113-32, both framing headers taken out of `sendFramingPolicy()`, for the browser check's framing step. The controls C113-01, for test_pages, & C113-02, for the browser check, each change a comment. Each entry says why its fault matters, in `Why`.
- **Run:** with T-HRCLOUD3-012, as its entry says.
- **Needs:** the tree it was written for. Each fault's text must be in its file exactly once. Its browser faults ran in Chrome for Testing 153.0.8010.12, driven by Playwright 1.63.0 for Python.
- **Checks:** none.
- **Can fail:** with it, T-HRCLOUD3-012 printed `KILLED` for every fault & `SURVIVED` for both controls, as its entry says. F113-09 was taken out of a draft of this list once it was seen to change nothing a tool can see, & is P113-01 now.
- **Twin:** none.
- **Limits:** a fault is only as strong as the check it names. Each release adds its own list.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this list is blob `c7984bc`, changed in the second delivery. Planted by T-HRCLOUD3-012 in Chrome for Testing 158.0.8127.107, its 29 entries came out as declared, & every file was put back. F113-31, new here, failed `a submit whose button the browser does not name closes the dialog as cancel, & sends nothing: [true, "confirm", 1]` in mode choice, & F113-32, new here, failed the framing step, `as the browser reports: nothing`, in mode none.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-014 `planter-check.json`

- **Path:** `Documentation/Build/Faults/planter-check.json`, at commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a`, HRCloud3 v1.1.3. HRCloud3's own, from v1.1.3, & byte for byte as the first delivery held it.
- **Owner:** the HRCloud3 product chat
- **Measures:** nothing by itself. It is the planter's own calibration: five faults, each run by test_administration, which must come out as one of each verdict the planter gives. P113-01 is an equivalent fault & must be `SURVIVED`. P113-02 is a real fault naming a check no suite holds & must be `KILLED ELSEWHERE`. P113-03 is a real fault declared as a control & must be `CAUGHT`. P113-04 names text its file does not hold & must be `NOT PLANTED`. P113-05 is F113-04 as `v1.1.3.json` declares it & must be `KILLED`. The planter must then exit `1`.
- **Run:** from the root of a copy of the tree, as root: `sudo python3 -I -B Documentation/Build/Faults/plant.py <copy of the tree> Documentation/Build/Faults/planter-check.json <results folder>`
- **Needs:** what T-HRCLOUD3-002 needs. It takes under a minute.
- **Checks:** none. Each fault's `Why` says the verdict it must get.
- **Can fail:** every verdict came out as its fault declares, as T-HRCLOUD3-012's entry says.
- **Twin:** none.
- **Limits:** it calibrates how the planter judges & exits, with the fastest suite. How each runner fails is calibrated by the faults `v1.1.3.json` runs through it.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this list is blob `2a1bf98`, byte for byte as the first delivery held it. With it T-HRCLOUD3-012 gave each fault the verdict it declares, & exited `1`, as its *Calibrated* line says, & as on 2026-12-10.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-015 `upgrade-cli.php`

- **Path:** `Documentation/Build/Upgrade/upgrade-cli.php`, in the v1.1.4 drop-in over `45847f0`, `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, as blob `f50eb2c`. The commit is named here once v1.1.4 is pushed. HRCloud3's own, from v1.0.4, in the repository from v1.1.3. Each release changes it to begin at the release before. At commit `ad6b07beb8d8238deb6ac4d926840a4f82735f8a` it walked v1.1.2 to v1.1.3, with 11 checks.
- **Owner:** the HRCloud3 product chat
- **Measures:** from v1.1.4, an installation of v1.1.3 upgraded to v1.1.4, & until then of v1.1.2 to v1.1.3, as README.md says: config.php keeps every value, `-v` finds nothing failed, `-fp` publishes what changed, a sign in held under v1.1.2 is traded as it was, every file reads as it was, &, from v1.1.3, an account keeps no appearance until it chooses one, & then every page it signs in to is drawn with it. From v1.1.4 it holds that the Engine is canon v5.1.4 with HRCloud3's changes, that the Engine's own record approves Bubblewrap & Tar to 01/01/2028, & that `-v` names the App Core, Notes & the Storage Core at v5.1.4ur.
- **Run:** from the root of either tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh php Documentation/Build/Upgrade/upgrade-cli.php <v1.1.3 tree> <v1.1.4 tree>`, where the v1.1.3 tree is a `git -c tar.umask=022 archive` of `45847f0`.
- **Needs:** what T-HRCLOUD3-001 needs, & both trees made `755` & `644`. It takes seconds.
- **Checks:** 13 in v1.1.4's copy, 11 in v1.1.3's. It prints each as `ok` or `FAIL`, & ends `N check(s) passed, F failed.`, & exits `0` only where every check passed.
- **Can fail:** with F114-08 planted, which `v1.1.4.json` says draws no page with the color a user chose, it printed `FAIL  her sign in from v1.1.3 is traded, & every page she is signed in to is still green whatever it carries, & dana's, kept by no choice, are as each carries` & exited `1`. F114-06 & F114-07 each made it print the `FAIL` line `v1.1.4.json` names, & with the control C114-02 it passed 13 of 13. Before v1.1.4: with F113-29 planted, which leaves the appearance `adoptAuthenticationIdentity()` names empty, it printed `FAIL  once she keeps green, every page she is signed in to is green whatever it carries, & dana's, kept by no choice, are as each carries` & exited `1`.
- **Twin:** none.
- **Limits:**
  - It upgrades one release, from the one before. An older installation is upgraded through each release in between.
  - Mail goes to `/bin/true`.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection, in the second delivery's tree or a scratch copy of it, where this tool is blob `6cc5fbc`, byte for byte as the first delivery held it, from a `git -c tar.umask=022 archive` of `8509e30`. 11 of 11 passed. Through T-HRCLOUD3-012, with F113-29 planted, it printed `FAIL  once she keeps green, every page she is signed in to is green whatever it carries, & dana's, kept by no choice, are as each carries` & exited `1`. Run again in the planter's copy once the file was put back, 11 of 11.
- **Calibrated:** 2026-12-11, by the Inspector for [REL-HRCloud3-v1.1.4](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.4.md), on v1.1.4's copy, blob `f50eb2c`, from a `git -c tar.umask=022 archive` of `45847f0`. 13 of 13 passed. Through T-HRCLOUD3-012, with `HRC3_OLD_TREE` naming that archive, F114-06 to F114-08 each failed the check `v1.1.4.json` names & exited `1`, F114-08 with `FAIL  her sign in from v1.1.3 is traded, & every page she is signed in to is still green whatever it carries, & dana's, kept by no choice, are as each carries`. With the control C114-02 it passed 13. Run again in the planter's copy once every fault was put back, 13 of 13.
- **Status:** CALIBRATED on 2026-12-11, for v1.1.4's copy & for v1.1.3's. Expires 2028-01-01.

## T-HRCLOUD3-016 `test_apps-cli.php`

- **Path:** `Documentation/Build/Tests/test_apps-cli.php`, in the v1.1.4 drop-in over `45847f0`, `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, as blob `ca0321c`. The commit is named here once v1.1.4 is pushed. HRCloud3's own, from v1.1.4, stamped v5.1.4ur as the Engine's suite it is.
- **Owner:** the HRCloud3 product chat
- **Measures:** the App Core, held to ABOUT_APPS.txt, against apps it writes into its scratch folder: the tree's own Notes, an app that asks for nothing, & one app for each way an app is refused, a link, a file it may not hold, a name outside the rules, too many files, a manifest that says too much or too little, & a version the application does not pin. What the core answers a browser is read from stand-ins for `header()`, `http_response_code()`, `headers_sent()` & `fpassthru()`: the page's policy & every other file's, the frame gate on `Sec-Fetch-Dest` & `Sec-Fetch-Site`, 403, 404 & 405 in a sentence, `nosniff`, `no-store`, `Cross-Origin-Resource-Policy cross-origin` & `Referrer-Policy no-referrer`, & the page that frames an app keeping its frames on this site.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_apps-cli.php`
- **Needs:** root, bubblewrap (0.9.0 used), & PHP 8.1 or later (8.3.6 used). No network. It takes a second.
- **Checks:** 80, reported as above.
- **Can fail:** with F114-20 planted, which sends an app's files `Cross-Origin-Resource-Policy: same-origin`, it printed `FAIL  & nosniff, no-store, loadable by the page of no site it runs as, & with no referrer` & exited `1`. F114-09 to F114-13 each made it print the `FAIL` line `v1.1.4.json` names, & with the control C114-03 it passed 80 of 80.
- **Twin:** none. T-HRCLOUD3-001's Part 16 asks the same core through the loader under php-cgi, & T-HRCLOUD3-008 in a browser.
- **Limits:**
  - It lifts the core into one process, so no browser runs. T-HRCLOUD3-008 holds what Chrome does with what the core sends.
  - It judges each header by its value, & not what a browser makes of it. `same-origin` on an app's files passed every check of the first draft, & stopped Notes in Chrome, which is why the check of that header names what a page of no site needs.
- **Calibrated:** 2026-12-11, by the Inspector for [REL-HRCloud3-v1.1.4](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.4.md), where this tool is blob `ca0321c`. 80 passed on the tested tree. Through T-HRCLOUD3-012, F114-09 to F114-13 & F114-20 each failed the check `v1.1.4.json` names & exited `1`, F114-20 with `FAIL  & nosniff, no-store, loadable by the page of no site it runs as, & with no referrer`, & with the control C114-03 it passed 80. Of the Inspector's own faults, I114-01, the frame gate reading `Sec-Fetch-Dest` alone, failed `an app's page asked for into a frame of another site is refused, 403, in a sentence in a sandbox` & named the 200 it was answered. Run again in the planter's copy once every fault was put back, 80.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-017 `v1.1.4.json`

- **Path:** `Documentation/Build/Faults/v1.1.4.json`, in the v1.1.4 drop-in over `45847f0`, `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, as blob `c2083ec`. The commit is named here once v1.1.4 is pushed. HRCloud3's own, from v1.1.4.
- **Owner:** the HRCloud3 product chat
- **Measures:** nothing by itself. It declares the faults v1.1.4's tools were calibrated with, & the tool & check that must catch each: 24 faults & 3 controls. F114-01 to F114-04 are in what canon took from HRCloud3 at v5.1.1, for test_userkeys & test_administration, F114-05 in canon's edge fetch, for test_install, & F114-06 to F114-08 for the upgrade test. F114-09 to F114-13 & F114-20 are in the App Core, for test_apps, F114-15 to F114-18 in the write action & the frame policy, & F114-24, v1.1.3's F113-32, both of the Engine's framing headers taken out, for test_hrcloud3, & F114-14, F114-19, F114-21, F114-22 & F114-23 in the page's half of apps, the sign in & the Files page, for the browser check. The controls C114-01 to C114-03 each change a comment. Each entry says why its fault matters, in `Why`.
- **Run:** with T-HRCLOUD3-012: `sudo python3 -I -B Documentation/Build/Faults/plant.py <copy of the tree> Documentation/Build/Faults/v1.1.4.json <results folder> [fault id ...]`. The upgrade faults need `HRC3_OLD_TREE` to name the v1.1.3 tree.
- **Needs:** the tree it was written for. Each fault's text must be in its file exactly once. Its browser faults ran in Chrome for Testing 153.0.8010.12, headless, driven by Playwright 1.63.0 for Python.
- **Checks:** none.
- **Can fail:** with it, T-HRCLOUD3-012 printed `27 declared, 27 planted. 27 as declared: 24 killed by the check named, 3 controls survived. 0 not as declared.` & exited `0`, & the copy it planted in matched the tree file for file afterwards.
- **Twin:** none.
- **Limits:**
  - A fault is only as strong as the check it names.
  - v1.1.4's changes to the browser check's steps that waited too little end races, & have no fault: no fault planted in one fails every run.
- **Calibrated:** 2026-12-11, by the Inspector for [REL-HRCloud3-v1.1.4](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.4.md), where this list is blob `c2083ec`. Planted by T-HRCLOUD3-012 in Chrome for Testing 158.0.8127.107, its 27 entries came out as declared: every fault was killed by the check it names, & the three controls survived. The workspace restarted while F114-14 ran, & the planter stopped there, with F114-01 to F114-13, C114-01 & C114-02 as declared. HRC3-Apps.js was put back from the archive, the copy then matched the tree, & the planter, given F114-14 to F114-24 & C114-03, printed `12 declared, 12 planted. 12 as declared: 11 killed by the check named, 1 controls survived. 0 not as declared.` & exited `0`.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## T-HRCLOUD3-018 `hrconvert2-check.sh`, HRCloud3's copy

- **Path:** `Documentation/Build/hrconvert2-check.sh`, in the v1.1.4 drop-in over `45847f0`, `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, as blob `66acf50`. The commit is named here once v1.1.4 is pushed. Canon's checker, which T-HRPROPRIETARY-002 registers, changed by HRCloud3 v1.1.4 & stamped v5.1.4ur. Canon v5.1.4's copy is v5.0.1.
- **Owner:** the HRCloud3 product chat, for this copy
- **Measures:** what canon's copy measures, as T-HRPROPRIETARY-002 says. HRCloud3's change is one: each of the contract's lists is read from its own line to the first `);` after it, that line too, as `hrconvert2-check.py` reads it. Canon's read from a list's line to the next `);` on a later line, so a list written on one line, as `$EngineAcceptedPipelines = array();` is, ran on into the next list, & a version pinned there, Notes's, was read as a pipeline's.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh bash Documentation/Build/hrconvert2-check.sh`
- **Needs:** what canon's copy needs. It takes a second.
- **Checks:** every check T-HRPROPRIETARY-002 names. On the v1.1.4 tree it checked 109 PHP files & printed `Every check passed.`
- **Can fail:** canon's copy, run on the v1.1.4 tree, printed a PIN finding, `the contract pins Notes & Resources/Pipelines/Notes/pipelineConfig.php is not installed`, & exited `1`, which is how the fault in it was found. HRCloud3's copy passes the same tree. Not yet planted as a declared fault.
- **Twin:** `hrconvert2-check.py`, T-HRPROPRIETARY-001, which reads the lists the same way.
- **Limits:** as T-HRPROPRIETARY-002's. Reconciliation is canon's: ENGINE_RECONCILIATION_HRCLOUD3.txt proposes the change.
- **Calibrated:** 2026-12-11, by the Inspector for [REL-HRCloud3-v1.1.4](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.4.md), where this tool is blob `66acf50`, by its own command inside T-HRPROPRIETARY-008. On the tested tree it checked 109 PHP files & printed `Every check passed.`, exit `0`. With `$EngineAcceptedPipelines = array('Fake' => 'v1.0.0');` on its one line it printed `PIN  the contract pins Fake & Resources/Pipelines/Fake/pipelineConfig.php is not installed` & exited `1`. With `$RequiredAppCoreVersion` moved to `v5.1.3ur` it printed `PIN  AppCore is pinned at 5.1.3ur & appCore.php declares 5.1.4ur` & exited `1`, & its twin, T-HRPROPRIETARY-001, said the same in the same words. Put back, every check passed, exit `0`. Canon's copy, T-HRPROPRIETARY-002 at `5c3eb01`, printed its *Can fail* line's PIN finding on the tested tree, the fault this copy corrects.
- **Status:** CALIBRATED on 2026-12-11. Expires 2028-01-01.

## Outside this register

Nothing, from v1.1.3. HRCloud3 v1.1.2's status notes cited evidence from tools kept in the HRCloud3 chat's workspace:

- the headless Chrome check & its runner;
- the vnu validation of the pages that check saves;
- the fault planters & their fault lists;
- the suite runner;
- the v1.1.1 to v1.1.2 upgrade test that [NCR-0002](../../RECORDS/NCR/NCR-0002.md) cites.

v1.1.3 commits each to the repository, & each has an entry above, from T-HRCLOUD3-006 to 015. The upgrade test NCR-0002 cites is the workspace copy T-HRCLOUD3-015 grew from, & its evidence stands as NCR-0002 records it. A list the builder kept in its workspace, planting F113-32 once in each of the six modes, is not registered, so what it showed is a reading. T-HRCLOUD3-008 records it beside the declared fault's run.

2026-12-10, recorded by the Inspector for REL-HRCloud3-v1.1.3. v1.1.3 commits these tools to `Documentation/Build`: `Tests/run-suites.sh`; `Browser/browsercheck.py`, `browsercheck.sh`, `shownames.php`, `contained-out.sh`, `run-browsers.sh` & `validate-pages.sh`; `Faults/plant.py`, `v1.1.3.json` & `planter-check.json`; & `Upgrade/upgrade-cli.php`. It also changes `Tests/test_pages-cli.php`, which so stops being canon's copy. None of them has an entry yet, so their evidence still does not count. [HOLD-0003](../../RECORDS/HOLDS/HOLD-0003.md).

2026-12-11, recorded by the Inspector for REL-HRCloud3-v1.1.3, on its re-inspection. Each tool named above now has an entry, from T-HRCLOUD3-006 to 015, & each is calibrated, so their evidence counts. The six runs of the builder's list stay a reading. This re-inspection ran the six modes with both headers taken out through T-HRCLOUD3-010 itself, & recorded them under T-HRCLOUD3-008.
