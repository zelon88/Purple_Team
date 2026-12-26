# DR-FFMPEG

**ID:** DR-FFMPEG
**Dependency:** FFMPEG
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts & identifies audio, video, streams & subtitles, as HRConvert2's own build.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch C, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Audio, Metadata, Stream, Subtitle, Video | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. It builds the approved build, by HRConvert2's `ffmpeg-build2.sh` at the commit that script pins, & the five pipelines & the profile are HRConvert2's. The unpinned head of release/6.1, which [NCR-0036](../../RECORDS/NCR/NCR-0036.md) named, is gone. |
| HRConvert2 | Audio, Metadata, Stream, Subtitle, Video | AUDITED | Build files: ffmpeg-build.sh 6117948c1cbfa5e5, ffmpeg-build2.sh 68e3469b9d4034e1 | 12/25/2026, judged to hold for v4.5.0's candidate 2, `898ac10`. Its `ffmpeg-build2.sh` differs from v4.4.9's in line 431 alone, which fetches libtool 2.4.7 from GNU's own server, as the script fetches m4, autoconf, automake, GMP & Nettle, & no longer through GNU's redirector to a mirror of its choosing, [NCR-0071](../../RECORDS/NCR/NCR-0071.md). The same release comes from either, & no hash is checked of it, as of no tarball the script fetches. The pin, the build & the profile are unchanged. Not new, & not in answer 1h: for libtheora the script fetches config.guess from the head of GCC's mirror on GitHub, & runs it. v4.4.9 ships `952d5fd1a6e407d1`. |
| HRCloud3 | Audio, Metadata, Stream, Subtitle, Video | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        ffmpeg
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               6.1
    License                                       LGPL-2.1
    Source                                        https://ffmpeg.org
    Maximum version                               -
    Build                                         e3cdf45b465347cf
    Build files                                   ffmpeg-build.sh 6117948c1cbfa5e5
                                                  ffmpeg-build2.sh 952d5fd1a6e407d1
    Sandbox profile                               ffmpeg ac762e4a51bc45c5
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as HRConvert2's own build of FFmpeg's release/6.1 branch, at the commit
                                                  Documentation/Build/ffmpeg-build2.sh pins, run under the ffmpeg sandbox profile, which never runs without a
                                                  sandbox. Upstream has moved on to 9.0, & at least one fix shipped there has no 6.1 backport, so moving the
                                                  pin to a branch upstream maintains is proposed. A fresh audit is due when the pin moves.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It demuxes & decodes every format it is handed, which makes it the largest parser in the
                                                  products.
    1b Recent CVEs, issues or exploits            release/6.1 took backports through n6.1.6, & the pin holds the 24 commits after that tag. At least one fix,
                                                  avcodec/adx's channel state, shipped in n9.0 alone, with no 6.1 backport when Chainguard last checked
                                                  (CGA-r4c8-9577-qmc2).
    1c Development activity & breakage risk       Very active. 9.0 is current, & 8.1 & 7.1 take point releases. 6.1's newest tag is n6.1.6.
    1d What it needs to function                  The file it reads & a folder to write in, & for the Stream pipeline a route to a stream's host through the
                                                  pinned hosts file alone.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the ffmpeg profile sets RequireSandbox. bisect.sh has not been run on
                                                  it.
    1f Security options & hardened configuration  Built from a pinned commit, with only the libraries ffmpeg-build2.sh names.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 FFmpeg's own git, at a pinned commit verified before the build, & each external library from its project's
                                                  release.
    1i Dependency traps for existing installs     The build enables GPL & non-free parts, so the program may be run but not redistributed, which is why each
                                                  host builds its own. A build takes a long time on a small board.
    2a System package versus a source build       A source build, so every host runs the same pinned code with the libraries the pipelines need. Ubuntu 24.04
                                                  carries 6.1.1 & Debian 12 carries 5.1.
    2b Build flags, libraries & features          Those ffmpeg-build2.sh passes, --enable-gpl-and-non-free among them.
    2c Minimum version & version edge cases       6.1, the manifest's floor.
    2d Licensing implications of the build        The manifest says LGPL-2.1, but this build enables GPL & non-free parts. It is built on each host & never
                                                  shipped.
    3a Distribution method                        Built from source on each host, & never bundled.
    3b Download source used                       FFmpeg's git, by commit, & each library's release.
    3c How an installer obtains this version      The application's --setup --install-depends runs ffmpeg-build.sh.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The script fetches only the pinned commit & refuses any other.
    3f Build script provided                      Yes. Documentation/Build/ffmpeg-build.sh & ffmpeg-build2.sh.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `6704bc27dbc8595f` | CURRENT |
