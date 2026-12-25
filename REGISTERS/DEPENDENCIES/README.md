# Dependency Register

**ID:** REG-005
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-21, with SOP-008, which the Owner approved

Every dependency a HonestRepair product runs, & whether it is approved, for what use & until when, under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). One file per dependency, `DR-<Dependency>.md`. An approval is written here once. The `DEPENDENCY_APPROVALS.txt` files the products ship are copies of it, which [`approval_check.py`](../../TOOLS/approval_check.py) writes & holds to this register.

## What an approval says

- **Its number.** The first is 1. A new text is a new approval, with the next number. A number is never reused.
- **Its use,** the facts it was given for, & the audit's answers, word for word as each product ships them.
- **Its scope:** a line for each product & the records it covers there, `Application` for `Documentation/DEPENDENCY_APPROVALS.txt` & a pipeline's folder for its own. A record that no line names is not covered.
- **Its History:** every approval the dependency has had, with the first 16 characters of the SHA-256 of its text, so a product that still ships an older one can be told from a product that ships something else.

| Standing | It means | Filled into the product |
| :--- | :--- | :---: |
| `AUDITED` | The audit read this product's own code & use. | Yes |
| `JUDGED` | The audit was made for another product, & was then judged to hold for the way this one runs it. The line says when & how. | Yes |
| `CARRIED` | The product took it from another product's record before SOP-008. The facts match, & nobody has yet judged the use. No new line may say this. | Yes |
| `NOT RUN` | The product ships the record with a pipeline it does not accept, so nothing runs. It is judged before the product accepts the pipeline. | Yes |
| `OUTSIDE` | The product ships the approval, & what the product runs is not what was approved. The line says why. | Never |

## Approved

<!-- approval_check.py --index writes from here -->
| Dependency | Approval | Expires on | HRProprietary | HRConvert2 | HRCloud3 | HRProtect |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| [7-Zip](DR-7-Zip.md) | 1 | 01/01/2028 | JUDGED 4 | AUDITED 4 | NOT RUN 4 | JUDGED 1 |
| [Account Tools](DR-Account-Tools.md) | 1 | 01/01/2028 | – | – | – | AUDITED 1 |
| [Assimp](DR-Assimp.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | NOT RUN 1 | – |
| [Blender](DR-Blender.md) | 2 | 01/01/2028 | JUDGED 2 | AUDITED 2 | – | – |
| [Bubblewrap](DR-Bubblewrap.md) | 1 | 01/01/2028 | – | – | CARRIED 1, NOT RUN 26 | – |
| [Bubblewrap](DR-Bubblewrap.md) | 5 | 01/01/2028 | AUDITED 27 | AUDITED 27 | – | AUDITED 5 |
| [Bubblewrap](DR-Bubblewrap.md) | 6 | 01/01/2028 | AUDITED 2 | AUDITED 2 | – | – |
| [Calibre](DR-Calibre.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | NOT RUN 1 | – |
| [ClamAV](DR-ClamAV.md) | 1 | 01/01/2028 | JUDGED 2 | AUDITED 2 | NOT RUN 2 | JUDGED 1 |
| [Dia](DR-Dia.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | NOT RUN 1 | – |
| [FFMPEG](DR-FFMPEG.md) | 1 | 01/01/2028 | JUDGED 5 | AUDITED 5 | NOT RUN 5 | – |
| [File](DR-File.md) | 1 | 01/01/2028 | – | – | – | AUDITED 1 |
| [Genisoimage](DR-Genisoimage.md) | 1 | 01/01/2028 | JUDGED 2 | AUDITED 2 | NOT RUN 2 | – |
| [Ghostscript](DR-Ghostscript.md) | 1 | 01/01/2028 | AUDITED 2 | AUDITED 2 | – | – |
| [ImageMagick](DR-ImageMagick.md) | 2 | 01/01/2028 | AUDITED 4 | AUDITED 4 | NOT RUN 4 | – |
| [Inkscape](DR-Inkscape.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | NOT RUN 1 | – |
| [Journalctl](DR-Journalctl.md) | 1 | 01/01/2028 | – | – | – | AUDITED 1 |
| [libOpenGL](DR-libOpenGL.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | – | – |
| [LibreOffice](DR-LibreOffice.md) | 2 | 01/01/2028 | AUDITED 2 | AUDITED 2 | NOT RUN 2 | – |
| [Mail Program](DR-Mail-Program.md) | 1 | 01/01/2028 | – | – | – | AUDITED 1 |
| [Mesa](DR-Mesa.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | – | – |
| [Mesa](DR-Mesa.md) | 2 | 01/01/2028 | JUDGED 1 | AUDITED 1 | – | – |
| [MeshLab](DR-MeshLab.md) | 1 | 01/01/2027 | – | – | NOT RUN 1 | – |
| [NumPy 3.14](DR-NumPy-3.14.md) | 1 | 01/01/2028 | – | – | NOT RUN 1 | – |
| [NumPy 3.14](DR-NumPy-3.14.md) | 2 | 01/01/2028 | – | AUDITED 1 | – | – |
| [NumPy 3.14](DR-NumPy-3.14.md) | 4 | 01/01/2028 | AUDITED 1 | – | – | – |
| [NumPy](DR-NumPy.md) | 2 | 01/01/2028 | JUDGED 2 | AUDITED 2 | – | – |
| [OpenSCAD](DR-OpenSCAD.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | NOT RUN 1 | – |
| [PDFInfo](DR-PDFInfo.md) | 1 | 01/01/2028 | AUDITED 2 | AUDITED 2 | – | – |
| [PHP Zip](DR-PHP-Zip.md) | 1 | 01/01/2028 | JUDGED 2 | AUDITED 2 | NOT RUN 2 | – |
| [pip 3.14](DR-pip-3.14.md) | 1 | 01/01/2028 | – | – | NOT RUN 1 | – |
| [pip 3.14](DR-pip-3.14.md) | 2 | 01/01/2028 | – | AUDITED 1 | – | – |
| [pip 3.14](DR-pip-3.14.md) | 4 | 01/01/2028 | AUDITED 1 | – | – | – |
| [Poppler Utils](DR-Poppler-Utils.md) | 1 | 01/01/2028 | JUDGED 2 | AUDITED 2 | NOT RUN 2 | – |
| [Prlimit](DR-Prlimit.md) | 2 | 01/01/2028 | AUDITED 1 | AUDITED 1 | – | AUDITED 1 |
| [PyMeshLab](DR-PyMeshLab.md) | 1 | 01/01/2027 | – | – | NOT RUN 1 | – |
| [Python 3.12](DR-Python-3.12.md) | 1 | 01/01/2028 | JUDGED 2 | AUDITED 2 | – | – |
| [Python 3.14](DR-Python-3.14.md) | 1 | 01/01/2028 | – | – | NOT RUN 1 | – |
| [Python 3.14](DR-Python-3.14.md) | 2 | 01/01/2028 | – | AUDITED 1 | – | – |
| [Python 3.14](DR-Python-3.14.md) | 4 | 01/01/2028 | AUDITED 1 | – | – | – |
| [RAR](DR-RAR.md) | 1 | 01/01/2028 | JUDGED 3 | AUDITED 3 | NOT RUN 3 | – |
| [ScanCore](DR-ScanCore.md) | 1 | 01/01/2028 | JUDGED 2 | AUDITED 2 | NOT RUN 2 | JUDGED 1 |
| [Syslinux Utils](DR-Syslinux-Utils.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | NOT RUN 1 | – |
| [Tar](DR-Tar.md) | 1 | 01/01/2028 | JUDGED 3 | AUDITED 3 | CARRIED 1, NOT RUN 2 | JUDGED 1 |
| [Tesseract](DR-Tesseract.md) | 2 | 01/01/2028 | AUDITED 1 | AUDITED 1 | NOT RUN 1 | – |
| [trimesh](DR-trimesh.md) | 1 | 01/01/2028 | JUDGED 1 | AUDITED 1 | – | – |
| [Zip](DR-Zip.md) | 1 | 01/01/2028 | JUDGED 3 | AUDITED 3 | NOT RUN 3 | – |
<!-- to here -->

`–` means the approval covers nothing in that product. The number beside a standing is how many of the product's records it covers.

## Not yet audited

Named in the products' records & approved in none. The number is how many of the product's records name it. Parsers of what a user uploads come first in the triage of early 2027 ([WO-0003](../../WORK_ORDERS/WO-0003_APPROVAL_RENEWAL_2027.md)).

| Dependency | HRProprietary | HRConvert2 | HRCloud3 | HRProtect |
| :--- | :---: | :---: | :---: | :---: |
| Apache | 1 | 1 | 1 | 1 |
| APK | 1 | 1 | 1 | 1 |
| AppArmor Utils | 1 | 1 | 1 | 1 |
| APT | 1 | 1 | 1 | 1 |
| Coreutils | 10 | 3 | 10 | 1 |
| Curl | 3 | 3 | 3 | 2 |
| Dasel | 1 | 1 | 1 | – |
| DNF | 1 | 1 | 1 | 1 |
| E2fsprogs | 1 | 1 | 1 | 1 |
| FFprobe | 1 | 1 | 1 | – |
| Findutils | 1 | 1 | 1 | 1 |
| Git | 2 | 2 | 2 | 1 |
| Graphviz | 1 | 1 | 1 | – |
| Grep | 1 | 1 | 1 | – |
| GXPS Utils | 1 | 1 | 1 | – |
| libEGL | – | 1 | – | – |
| MAT2 | 1 | 1 | 1 | – |
| msgconvert | 1 | 1 | 1 | – |
| Pacman | 1 | 1 | 1 | 1 |
| Pandoc | 1 | 1 | 1 | – |
| PDFSeparate | 1 | 1 | 1 | – |
| PDFUnite | 1 | 1 | 1 | – |
| Perl | 1 | 1 | 1 | – |
| PHP | 2 | 2 | 2 | 2 |
| PHP Ext Installer | 1 | 1 | 1 | 1 |
| PHP OpenSSL | 1 | 1 | 1 | 1 |
| PHP Pcntl | 1 | 1 | 1 | 1 |
| PHP Posix | 1 | 1 | 1 | 1 |
| PHP Sodium | 1 | 1 | 1 | 1 |
| PHP Zlib | 2 | 2 | 3 | 1 |
| Potrace | 1 | 1 | 1 | – |
| Procps | 4 | 4 | 4 | 1 |
| Python 3 | 2 | 1 | 2 | – |
| Resvg | 1 | 1 | 1 | – |
| Shell | 1 | 1 | 1 | 1 |
| Systemd | 1 | 1 | 1 | 1 |
| Util-linux | 1 | 1 | 1 | 1 |
| XeLaTeX | 2 | 2 | 2 | – |
| Xvfb | 1 | – | 1 | – |
| XZ Utils | – | 1 | – | – |
| yq | 1 | 1 | 1 | – |
| YUM | 1 | 1 | 1 | 1 |
