# WO-0020 The configuration utility reads config.php as PHP does

**ID:** WO-0020
**Status:** DONE
**For:** Canon. Each product takes it with the Engine.
**Size:** Small: one function, one look before a file is put in place, & a suite
**Waits for:** nothing
**Answers:** [NCR-0069](../RECORDS/NCR/NCR-0069.md)
**Opened:** 2026-12-23

## Why

`--config --repair` can put a setting an administrator changed back to its default, while it says that no existing value is changed. A server that kept files for good lost one by it, one closed to strangers let one in, & in HRCloud3 a library that was encrypted went on in the clear. HRConvert2 v4.4.9, HRProprietary v5.1.7 & HRCloud3 v1.1.6 went out with it by the Owner's concession, which says that its fix is first in canon's next version.

## What to build

1. **The utility finds every setting PHP would,** whatever stands behind its value. `parseConfigFile()` in the Setup Core takes a setting to end where a line ends with `;`. `readConfigSettings()`, in the same file from v5.1.7, reads by PHP's own tokenizer, & found every setting of each shape under *Tests*. *Recommended:* one reading for both, which also gives the lines a reset takes out.
2. **A repair proves what it says.** Before the new file is put in place, every setting the old one had is read from both, as PHP would load it. Where one differs, but for the stamp a repair is asked to raise, nothing is put in place & the message names it.
3. **A reset takes out the setting it was asked for,** its description with it, & nothing else.
4. **`-v` names a setting that `config.php` sets twice,** because an earlier repair may have left one so, & nothing says it today. It names the line that counts.

## Tests, including the ones that must fail

- A `config.php` with a comment behind a value, by `//`, `#` & `/* */`, & the next setting changed: through a repair & through a reset.
- The same with a comment behind an array over several lines, & with two settings on one line. v5.1.7's utility misses the next setting in each of these five.
- A comment behind a value whose next setting is an array over several lines, as `$MarkPageComponents` & `$Libraries` are in HRCloud3, through a repair. The array is as it was.
- A value that holds `;` or `//` in its text, which v5.1.7 reads right, & still must.
- With item 1's reading put back to v5.1.7's, item 2 stops the repair & names the setting.

## Done means

A canon release carries it, & its Inspector saw each test fail without it. NCR-0069 closes when each product has taken it. HRCloud3's README.md says that the repair "keeps every value you set", which is so from then on.

2026-12-23, recorded by the Quality Manager. It is the first item of [WO-0021](WO-0021_CANON_NEXT.md).

2026-12-31, recorded by the Quality Manager. **Done,** in canon v5.2.1, released on 12/26, as WO-0021's first item. Each product takes it with the Engine.
