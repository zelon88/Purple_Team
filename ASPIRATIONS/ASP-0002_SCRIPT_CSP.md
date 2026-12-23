# ASP-0002 A script Content-Security-Policy with nonces

**ID:** ASP-0002
**Status:** SHAPED
**Product:** HRProprietary, & every application that serves pages
**Answers:** HRCloud3 v1.1.2 residual risk 1

Pages use inline scripts & send no script policy. A nonce-based `script-src` would close most of the path from an injection to a stolen key. It is a bite of its own: every inline script needs the page's nonce, & every page needs testing in a browser.

2026-12-09, MN-0002. Approved for Canon. Engine page work, not tooling.
