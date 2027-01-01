# WO-0028 Each install document says what a hardened web server service does, Ubuntu 26.04's first

**ID:** WO-0028
**Status:** READY
**For:** a Tester, or the Owner, for item 1. HRConvert2, canon & HRCloud3 for item 2
**Size:** Small
**Waits for:** nothing for item 1. Item 2 waits for item 1's record, & goes out with each product's next version
**Answers:** [NCR-0114](../RECORDS/NCR/NCR-0114.md) part 1
**Opened:** 2027-01-01, by the Owner's word at 3:59 PM EST to canon's Builder: "Yes on the order for docs. We need to be deliberate or it's gonna be ncr city"

## Why

On Ubuntu 26.04, with Apache as it installs, nothing converts, & no document says so. What canon's Builder saw was Ubuntu 26.04's own packages run in namespaces, with no AppArmor in force, so a document written from it could tell an administrator what is not so on a real server. The Owner asked for documents alone, & for care: one run on a real server first, then the words.

## What to build

| | What | For |
| :---: | :--- | :--- |
| 1 | **One run on a real Ubuntu 26.04 server,** AppArmor in force, Apache & its PHP module from Ubuntu's packages, & HRConvert2 v4.5.1 installed as its installation instructions say. Convert a txt to odt, an srt to vtt, an epub to pdf & a model to a picture, & read the log & `-v`, with the service as Ubuntu installs it, with each of the five options of NCR-0114 off alone, with all five off, & with MemoryDenyWriteExecute off as well. A server of the Owner's does, or GitHub's `ubuntu-26.04` runner, a real 26.04 machine with systemd, by a workflow the Quality Manager adds in Town_Archive after v4.5.1's release | A Tester, or the Owner |
| 2 | **Each install document that is reached says what item 1 showed:** what the service's options take away, which to take off & how, in a drop-in file, what MemoryDenyWriteExecute costs, & that `-v` in a shell cannot see a service's limits. It says Ubuntu 26.04 is supported only where the Owner says so. It never offers PHP-FPM, which neither HRConvert2 nor canon supports | HRConvert2's installation instructions. Canon's `ABOUT_NETWORK_ISOLATION.txt`, which has a first section from v5.2.2's candidate 4. HRCloud3's, if a page of it converts |

**Not in it:** the log's words. The Owner's word covers documents alone. HRProtect, which scans from root's command line, & HRConvert2's image, which has no systemd.

## Tests, including the ones that must fail

- **Item 1:** with the service as Ubuntu installs it, the conversions fail, as on v4.5.0. If they do not, item 1's record says why, before any document is written.
- **Item 2:** each line is read against item 1's record, & a line that record does not show is taken out.

## Done means

Item 1's record is in this order's notes, & each reached product's released install document says what it showed.
