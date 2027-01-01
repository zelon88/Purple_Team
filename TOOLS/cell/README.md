# The test cell

**One clean machine, built once, for every inspection of every product.** An inspection used to begin with an hour of building a server, & each Inspector built its own. Here a server is an image that already stands. A machine is made from it in a hundredth of a second, used, & thrown away.

It does the machine's part of an inspection, [WI-003](../../WI/WI-003_RELEASE_INSPECTION.md) step 1, & prints a short table. An Inspector reads the table, & opens a log only where a line is not `PASS`.

## Inspect a release

As root, on Ubuntu, from the root of this repository, with a clone of the product beside it:

```
apt-get install -y mmdebstrap zstd
bash TOOLS/cell/cell.sh build
python3 TOOLS/cell/inspect.py prepare HRCloud3 ../HRCloud3 v1.1.5
python3 TOOLS/cell/inspect.py HRCloud3 ../HRCloud3 v1.1.5 v1.1.6
```

Only the last line is an inspection. The first two are once for a workspace, & the third is once for each release people run. A final that waits in Town_Archive is named by its commit there, with `--in=../Town_Archive`.

**Images that are built already** can be fetched instead of made, where the account can read Town_Archive: `bash TOOLS/cell/fetch.sh hrcloud3-v1.1.6-tests`. Those hold what this workspace may not reach. A workflow in Town_Archive builds them once a release is out. A claude.ai workspace's tar saves an image's links as plain files, & `fetch.sh` puts them back, because the Owner confirmed the images are ours, [NCR-0107](../../RECORDS/NCR/NCR-0107.md). It refuses an image here that is not the store's, such as one made here, so fetch into another place with `CELL_HOME=<folder>`.

## How long it takes

Seen on 2026-12-23 in a claude.ai workspace with two processors, on the three releases that had just gone out, each against the version before it:

| | The server, made once | Gates | Every suite | Upgrades | End to end | Clean install | All of it |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| HRCloud3 v1.1.6 | 37 s | 15 s | 70 s, 21 suites | 2 s | – | 21 s | **1 min 48 s** |
| HRConvert2 v4.4.9 | 8 min 38 s | 21 s | 32 s, 26 suites | 14 s | 3 min 14 s | 8 min 51 s | **13 min** |
| HRProprietary v5.1.7 | 7 min 35 s | 18 s | 3 min 20 s, 58 on two examples | 5 s | – | 9 min 58 s | **14 min 35 s** |

All three gave no `FAIL`, as their release records say. The clean install is most of it, because it builds what the documents have an administrator build. `--without=install` leaves it out, & `--only=install` runs it beside the reading.

## Try what is new

`--keep=try-it` leaves the upgraded server behind as the image `try-it`. A machine made from it serves its pages to this computer, for as long as the command runs:

```
bash TOOLS/cell/cell.sh new try try-it
bash TOOLS/cell/cell.sh in try bash -c 'apachectl start; sleep 1h' &
curl http://localhost/HRProprietary/HRCloud3/cloudCore.php
```

It has this computer's own network, so a browser here opens it too, & port 80 has to be free.

## Look at one line of a document

A machine already stands where most lines say to run them. This makes a server with v1.1.5 on it, runs the command, & throws the server away:

```
bash TOOLS/cell/cell.sh new look hrcloud3-v1.1.5
bash TOOLS/cell/cell.sh in look php /DATA/HRCloud3/Application/cloudCore.php -v
bash TOOLS/cell/cell.sh drop look
```

`cell.sh keep look <image>` keeps what was done in it as another image, such as an upgraded server. `cell.sh` alone prints every command.

## What is here

| | |
| :--- | :--- |
| `cell.sh` | Makes, runs, resets & keeps machines. It needs root & a kernel with overlayfs. |
| `inspect.py` | Runs each step of an inspection in machines of its own, several at once, & prints the table. |
| `fetch.sh` | Fetches images that are built already from Town_Archive, & checks & loads each. It needs `gh` & Python 3. |
| `relink.py` | Puts back the links of an image that a claude.ai workspace's tar saved as plain files. `fetch.sh` runs it. |
| `runs.py` | Splits a candidate's rounds & planted faults into parts, runs one part in a machine, & gathers the parts' logs. Town_Archive's workflow *Test run* runs the parts at once on GitHub's machines, T-PURPLE-013. |
| `tests/` | `cell_tests.sh`, the machines' own tests, as root, & with no machine, `suites_tests.py`, how each suite is written, `relink_tests.py`, how links are put back, & `runs_tests.py`, how a run is split & read back. |
| `inside/` | What runs inside a machine: the documented install, a look at what is installed, both ways of upgrading, & a stand-in for GitHub, so an installation can update to a release that is not out yet. |

## What it cannot see

- **It is not a whole computer.** It has no systemd, so a service, a timer & a limit set through one are not tried. It has no AppArmor of its own, so what Ubuntu's restriction on namespaces does to a sandbox is not either. Those are the product team's to run on a machine that has them, & the Owner's on PuterVIIII.
- **It is no boundary.** It shares the kernel of the computer it runs on. Run nothing in it that you would not run there.
- **It has what its workspace can reach.** Where a workspace's network refuses a host, what that host holds is not installed, & the table says what is not there. In a claude.ai workspace that is HRConvert2's FFMPEG, Python 3.14 & Calibre. An image fetched from Town_Archive has them.
- **It has no virus signatures.** ClamAV is installed with no database, in HRConvert2 v4.5.0's image too, so a test that needs one says `NotScanned` here as well, [NCR-0107](../../RECORDS/NCR/NCR-0107.md).
- **It judges nothing it was not given a rule for.** It shows that what worked still works. Whether what is new is right is for the Inspector, in steps 2 to 5.

## Changing it

It is a measuring instrument, registered in [TR-Purple_Team](../../REGISTERS/TOOLS/TR-Purple_Team.md). **It changes between releases & never during one,** so that every inspection of a round was measured with the same one. A change is seen to fail on a planted fault first, as the register says.

To add a product, give it a line in `PRODUCTS`, in `inspect.py`.
