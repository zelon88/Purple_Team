# TR-HRCloud3 Tool Register

**Product:** HRCloud3
**Repository:** https://github.com/zelon88/HRCloud3
**Owning chat:** the HRCloud3 product chat
**Last updated:** 2026-12-10

Every entry is at commit `8509e30260a9616704eb33893600f8c0abafaac0`, HRCloud3 v1.1.2. Two suites are HRCloud3's own. Three are canon's Engine suites that HRCloud3 changed, so they differ from canon v5.1.0, which HRCloud3 carries, & from canon v5.1.1. Every other test, checker & harness under `Documentation/Build` is byte for byte canon v5.1.0's, & is canon's to register. The Tests README differs too, but it is a document, not a tool. Each suite makes its own fixtures as it runs, & the repository holds none.

**Calibrated on 2026-12-10.** The Inspector for [REL-HRCloud3-v1.1.3](../../RECORDS/RELEASES/REL-HRCloud3-v1.1.3.md) calibrated all five suites under WI-003, in a scratch copy of the v1.1.3 drop-in over `8509e30`, each by its own command below, run whole. Each passed the tested tree, failed on a planted fault it exists to catch, & passed again with the file put back byte for byte, & each failure named its check & what it saw. T-HRCLOUD3-003 & 004 are this commit's byte for byte. T-HRCLOUD3-001, 002 & 005 were calibrated on v1.1.3's copies, which are not at a commit yet, & their entries still describe v1.1.2's. Each entry's *Calibrated* line declares its fault, so another Inspector can plant the same one. Every calibration expires on 2027-01-01, under SOP-007.

## Summary

| ID | Tool | Kind | Status | Expires |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCLOUD3-001 | `Documentation/Build/Tests/test_hrcloud3-cli.php` | Suite | CALIBRATED, v1.1.3's copy | 2027-01-01 |
| T-HRCLOUD3-002 | `Documentation/Build/Tests/test_administration-cli.php` | Suite | CALIBRATED, v1.1.3's copy | 2027-01-01 |
| T-HRCLOUD3-003 | `Documentation/Build/Tests/test_storage-cli.php` | Suite | CALIBRATED | 2027-01-01 |
| T-HRCLOUD3-004 | `Documentation/Build/Tests/test_encryption-cli.php` | Suite | CALIBRATED | 2027-01-01 |
| T-HRCLOUD3-005 | `Documentation/Build/Tests/test_userkeys-cli.php` | Suite | CALIBRATED, v1.1.3's copy | 2027-01-01 |

Every suite reports the same way. It prints `FAIL  <label>  [<detail>]` for each check that fails, & ends with `<suite>: N checks, P passed, F failed.` It exits `0` only when every check passed, `1` when any failed, & `4` after `STOPPED.` & a reason when it could not run. Outside its runner, or anywhere it could write this machine, it stops before it runs anything. A fault run sets `HRP_STOP_AT_FIRST_FAILURE=1`, so the suite ends at its first `FAIL` line.

## T-HRCLOUD3-001 `test_hrcloud3-cli.php`

- **Path:** `Documentation/Build/Tests/test_hrcloud3-cli.php`, at commit `8509e30260a9616704eb33893600f8c0abafaac0`. HRCloud3's own, from v0.9.8.
- **Owner:** the HRCloud3 product chat
- **Measures:** HRCloud3 installed & run end to end, as root, an administrator & a user would run it, from the command line & through its loader under php-cgi, at every encryption level & with compression.
- **Run:** from the root of the HRCloud3 tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh php Documentation/Build/Tests/test_hrcloud3-cli.php`
- **Needs:**
  - root, bubblewrap (0.9.0 used), & `/DATA` & `/var/www/html` present for the runner to lay memory over;
  - PHP 8.1 or later (8.3.6 used), with its sodium, zlib, mbstring & posix extensions;
  - `php-cgi`, `runuser`, & a `www-data` account;
  - no network;
  - about a minute to run.
- **Checks:** 263, reported as above.
- **Can fail:** seen on 2026-12-06 on the v1.1.2 tree, by the suite's draft of 261 checks. The check that failed is unchanged at this commit. With HRAI's three words for the Admin page taken out of `assistantPageWords()` in `cloudCore.php`, it printed `FAIL  HRAI opens the Admin page for alice, & never for bob` & exited `1`.
- **Twin:** none.
- **Limits:**
  - php-cgi stands in for Apache, so a web server's own configuration is not seen.
  - No browser runs, so no script, rendering or console error is seen.
  - Mail goes to a stand-in.
  - It runs on one machine, with one PHP & no network.
- **At this commit:** run from a `git -c tar.umask=022 archive` of `8509e30`, it fails 2 of 263 checks, `the installed copy publishes the loader & the interface's 16 files a browser fetches  [.github DATA UI cloudCore.php]` & `the installed copy's -v reports the installation & the hosted location as they are`, & exits `1`. The repository's `.github` folder is copied into the hosted location, & `-fp` keeps it there by canon's design. v1.1.3's copy installs the tree without `.git` & `.github`. Seen by the Inspector for REL-HRCloud3-v1.1.3 on 2026-12-10.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRCloud3-v1.1.3, on v1.1.3's copy, which is not at a commit yet & holds 271 checks. 271 passed on the tested tree. With `adoptAuthenticationIdentity()` naming no appearance, `'Appearance' => array());` in place of `'Appearance' => accountAppearance($accountRecord));`, which is v1.1.3's declared fault F113-10, 3 of 271 failed, the first `every page she is signed in to is drawn with them, whatever its request carries`, & it exited `1`. Put back, 271.
- **Status:** CALIBRATED on 2026-12-10, for v1.1.3's copy. Expires 2027-01-01.

## T-HRCLOUD3-002 `test_administration-cli.php`

- **Path:** `Documentation/Build/Tests/test_administration-cli.php`, at commit `8509e30260a9616704eb33893600f8c0abafaac0`. HRCloud3's own, from v1.1.2.
- **Owner:** the HRCloud3 product chat
- **Measures:** what the Engine gives an administrator's page, held to ABOUT_AUTHENTICATION.txt & ABOUT_LOGGING.txt:
  - the four account actions, the password each asks for again, & the order of their refusals;
  - every account described;
  - `--account`'s disable & enable ending sign ins;
  - the newest warnings & errors read back out of the log, past links, a FIFO & a file with two names.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_administration-cli.php`
- **Needs:** root, bubblewrap, & PHP 8.1 or later, with its sodium, mbstring & posix extensions. No network. It takes seconds.
- **Checks:** 50, reported as above.
- **Can fail:** seen on 2026-12-06 on the v1.1.2 tree, by the suite's draft of 48 checks. The check that failed is unchanged at this commit. With the guard in `checkSignInPassword()` turned off, the one that answers an account that is not an administrator's `admin-only` before any password is checked, it printed `FAIL  for administration, an account that is not an administrator's is answered admin-only whatever password it gave, which is never checked or counted, & each is a warning` & exited `1`.
- **Twin:** none.
- **Limits:**
  - It lifts the Engine's functions into one process, so no web request, page or script is seen. `test_hrcloud3-cli.php` drives those.
  - A race or a failed write happens only where a stand-in makes it happen.
  - It reads logfiles it writes, & not a live server's.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRCloud3-v1.1.3, on v1.1.3's copy, which is not at a commit yet & holds 60 checks. 60 passed on the tested tree. With `appearanceChoiceIsUsable()` taking dots & slashes, v1.1.3's F113-01, 4 of 60 failed, the first `an account keeps no choice where its record keeps none, keeps something that is no choice, or keeps no list of them`. With `($languageWasSent && !$languageIsUsable) or ` taken out of the appearance action, F113-05, 5 of 60 failed, the first `a page that sends no choice, or one that is not a choice beside one that is, is appearance-invalid, & nothing of either is kept`. Each exited `1`, & put back, 60.
- **Status:** CALIBRATED on 2026-12-10, for v1.1.3's copy. Expires 2027-01-01.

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
- **Status:** CALIBRATED on 2026-12-10. Expires 2027-01-01.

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
- **Status:** CALIBRATED on 2026-12-10. Expires 2027-01-01.

## T-HRCLOUD3-005 `test_userkeys-cli.php`

- **Path:** `Documentation/Build/Tests/test_userkeys-cli.php`, at commit `8509e30260a9616704eb33893600f8c0abafaac0`. Canon's suite, changed by HRCloud3 v1.1.2, where it lifts `checkSignInPassword()`.
- **Owner:** the HRCloud3 product chat, for this copy
- **Measures:** each user's own encryption keys, as the Authentication Core keeps them, with every key it is handed opened again with sodium alone:
  - given at sign in, kept through each exchange of the key, & wrapped again by a new password;
  - locked by a reset & unlocked by a recovery key;
  - `--Recovery Keys--`;
  - the terms of service & the privacy policy a user agrees to.
- **Run:** from the root of the tree under test, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_userkeys-cli.php`
- **Needs:** root, bubblewrap, & PHP 8.1 or later, with its sodium extension. No network. It takes about 15 seconds.
- **Checks:** 60, reported as above.
- **Can fail:** seen on 2026-12-03 on the v1.0.4 tree, & not yet at this commit. With `required` taken out of the values the Authentication Core accepts for `--Recovery Keys--`, it printed `FAIL  --Recovery Keys-- is read as offered, required or forbidden, & anything else is offered, with one warning in a process, & -v says which` & exited `1`. That check is unchanged here, & the same fault still plants, in `readRecoveryKeySetting()`.
- **Twin:** none.
- **Limits:**
  - A stand-in takes the Storage Core's place.
  - No page & no mail server is seen.
  - Everything runs in one process.
  - Like canon's copy, T-HRPROPRIETARY-028, it does not hold `--account --password` ending every sign in made with the old password. With the Generation increment taken out of `changeAccountByAdministrator()`'s password branch in v1.1.3, it passed 60 of 60, & so did test_administration, & test_hrcloud3 271 of 271. NCR-0014.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRCloud3-v1.1.3, on v1.1.3's copy, which is not at a commit yet, lifts v1.1.3's four new functions & holds 60 checks. 60 passed on the tested tree. With `required` taken out of the values `readRecoveryKeySetting()` accepts, the fault its *Can fail* line names & v1.1.3's F113-15, 1 of 60 failed, `--Recovery Keys-- is read as offered, required or forbidden, & anything else is offered, with one warning in a process, & -v says which`, & it exited `1`. Put back, 60.
- **Status:** CALIBRATED on 2026-12-10, for v1.1.3's copy. Expires 2027-01-01.

## Outside this register

HRCloud3 v1.1.2's status notes also cite evidence from tools kept in the HRCloud3 chat's workspace. They are not in the repository, so they cannot be registered here:

- the headless Chrome check & its runner;
- the vnu validation of the pages that check saves;
- the fault planters & their fault lists;
- the suite runner;
- the v1.1.1 to v1.1.2 upgrade test that [NCR-0002](../../RECORDS/NCR/NCR-0002.md) cites.

Under SOP-007, their evidence counts only once they are committed to the repository & registered.

2026-12-10, recorded by the Inspector for REL-HRCloud3-v1.1.3. v1.1.3 commits these tools to `Documentation/Build`: `Tests/run-suites.sh`; `Browser/browsercheck.py`, `browsercheck.sh`, `shownames.php`, `contained-out.sh`, `run-browsers.sh` & `validate-pages.sh`; `Faults/plant.py`, `v1.1.3.json` & `planter-check.json`; & `Upgrade/upgrade-cli.php`. It also changes `Tests/test_pages-cli.php`, which so stops being canon's copy. None of them has an entry yet, so their evidence still does not count. [HOLD-0003](../../RECORDS/HOLDS/HOLD-0003.md).
