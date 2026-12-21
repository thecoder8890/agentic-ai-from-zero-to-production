# Pre-Launch Checklist

Do not publish or announce externally until every gate below is confirmed:

- [ ] Confirm GitHub owner/organization, repository slug (`awesome-ai-agent-engineering`), and visibility with maintainer.
- [ ] Verify `git ls-files` contains zero `.xlsx` files, zero `.private/` files, and zero API keys/secrets.
- [ ] Run `python3 scripts/validate_catalog.py` (0 errors).
- [ ] Run `python3 scripts/generate_catalog.py && python3 scripts/export_catalog.py` with clean `git diff`.
- [ ] Run `python3 -m unittest discover -s tests -v` (all offline tests passing).
- [ ] Confirm README Quick Start commands work from a fresh clone.
- [ ] Replace `<REPO_URL>` placeholders in `launch/announcement-drafts.md` with the actual verified GitHub URL.
- [ ] Configure GitHub repository description, topics, private vulnerability reporting, and issue labels (`good first issue`, `help wanted`, `documentation`, `catalog`, `link health`, `example`, `security`, `needs verification`).
- [ ] Publish `v0.1.0` release notes only after remote CI passes on `main`.
