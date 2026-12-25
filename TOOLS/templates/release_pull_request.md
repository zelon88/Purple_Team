<!--
Release pull request. Title it "Release <Product> vX.Y.Z".
The release gate checks this description. It fails while any box is unticked,
or while Owner acceptance is empty or still this template's text.
-->

## Release

- **Product & version:** <Product> vX.Y.Z
- **Release record:** RECORDS/RELEASES/REL-<Product>-vX.Y.Z.md in zelon88/Purple_Team
- **Base:** the commit this drop-in was built on

## Owner acceptance

Describe, in your own words, what you tested by hand, on which machine, & what you saw. A sentence that could be pasted into any release is not acceptance. If the release falls short of what you intended, say what was wanted, what was built, & where the difference went.

## Checklist

- [ ] The Inspector's release record says PASS, or I released its hold by concession & name that hold above. No hold is open.
- [ ] I froze this design before the full suite ran, under SOP-004.
- [ ] Every version stamp follows SOP-005's rule, or the status notes name my call.
- [ ] Nothing in the status notes or the CHANGELOG entry tells, before its day, anything SOP-002 says waits.
- [ ] Every dependency approval this release carries was approved by me, or it carries none.
- [ ] Tag decision made under SOP-005, & written below.

## Tag

Tag this release: yes or no, & why. If yes, the upgrade from the previous tag was tested on:
