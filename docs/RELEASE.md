# Public preview gate — 1.0.0-rc.10

RC10 is a private preview candidate, not stable.

- [x] Local Linux / Python 3.12 regression suite: 81 tests.
- [x] Linux offline installable-skill package verified separately. This does not confirm conversational activation in ChatGPT, Claude or Gemini.
- [x] MIT applies only to original source and associated developer documentation, see [license and scope](RIGHTS-AND-LICENSE.md).
- [ ] Run GitHub Actions on this exact commit for Linux, Windows and macOS with Python 3.10 and 3.12. If hosted ARM capacity prevents the macOS run, use the manual Intel workflow as a documented fallback, not as ARM validation.
- [ ] Complete the relevant steps in [Host acceptance](HOST-ACCEPTANCE.md) before advertising working installation/activation per host.
- [ ] Confirm scope for public **pre-release** v1.0.0-rc.10. Attach the skill archive and its exact SHA-256 manifest. Do not mark as stable.
- [ ] After publication, verify anonymous asset download and checksum. The last public preview v1.0.0-rc.9 remains the rollback link. Treat Pages deployment as a separate task.
