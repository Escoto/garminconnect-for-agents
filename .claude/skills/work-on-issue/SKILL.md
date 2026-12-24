---
name: work-on-issue
description: Work on a GitHub issue of garminconnect-for-agents in its own branch, from the first read of the issue to a pull request. Use when the user asks to start, continue or finish an issue, or to expose a library method or command.
---

# Work on an issue

1. Read the issue with `gh issue view <number>`. If it needs another issue first, make sure that the other issue is closed.
2. Update `main`. Create the branch `issue-<number>-<short-name>` from it.
3. For each library method, read its source in the installed `garminconnect` package. Follow the helper methods that it calls. If it changes data, stop and tell the user. Do not expose it.
4. Make sure that the library does not already do the work. Add only what is really required. If you think that more is necessary, ask the user first.
5. Write the minimum code. Write a test for each function in the test file that has the same name as the source file.
   To permit a library method, add its name to `READS` in `proxy.py`.
6. Run `poetry run pytest`. All tests must pass.
7. If a saved login exists, run the new read commands one time. Report only the result and the field names, not the user's values.
8. Update `docs/status.html`. Its last section gives the steps. If a command changed, update the README. If a rule changed, update `AGENTS.md`.
9. Show the user the result. Commit, push and open a pull request only when the user asks. Put `Closes #<number>` in the pull request.
10. After the push, make sure that the Tests workflow passes on Ubuntu and Windows.
