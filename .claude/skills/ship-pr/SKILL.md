---
name: ship-pr
description: Commit, push, open a pull request to dev and merge it, following the project's git rules (branch names, commit format, no attribution lines, merge commits, never touching stage or main). Use whenever a change in any of the project's repositories is ready.
---

# Ship a pull request

Rules from `ai/AGENTS.md` (Git and pull requests):

1. Check the GitHub account is `iam-nazmul` (`gh auth status`). If it is another account, stop and ask.
2. Work on a branch from `dev`: `batch-rows-<first>-<last>-<short-title>` for a batch (one commit per row), `f-mxx-yy-short-title` for a row built alone, `chore-...` or `tooling-...`.
3. Commit message:
   ```
   [F-M03-01]: Short title

   - What changed and why
   ```
   Subject `[F-Mxx-yy]:`, `[chore]:` or `[tooling]:`. A batch pull request title is `[batch]: Rows <first> to <last>, <short title>` with one body bullet per row. Every body line starts with `- `. No `Co-authored-by` trailer and no "Generated with" line in commits or pull requests.
4. Run the repository's full checks first (docs: `python3 tools/spec_check.py`; code repositories: the check command their app notes name).
5. `git push -u origin <branch>`, then `gh pr create --base dev --title "<subject>" --body "<bullets>"`.
6. Wait for the CI checks (`gh pr checks --watch`). Fix failures on the same branch.
7. Merge with `gh pr merge --merge --delete-branch`. Never force-push, skip hooks, change git config, or merge into `stage` or `main` (those belong to the user).
8. Pull `dev` locally.
