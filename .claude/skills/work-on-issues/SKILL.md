---
name: work-on-issues
description: Work on two or more GitHub issues of garminconnect-for-agents in a row, one branch and one merged pull request for each issue. Use when the user names a range or a number of issues or tickets, for example "let's do issues 15 to 17", "do the next 7 open issues one by one" or "continue with the following 3 tickets".
---

# Work on many issues in a row

## Start

1. Find the issues. "15 to 17" includes the two end numbers. "The next 7" means the first 7 rows of the open issues table in `docs/status.html`. Ignore closed issues.
2. Tell the user the list and start. Ask only if it is not clear which issues the user means.
3. If `OPEN_QUESTIONS.md` exists in the root folder, tell the user what it contains. Keep its items.

The request permits you to commit, push, open and merge the pull requests of these issues. It does not permit a release, a tag or a version change.

## For each issue

Complete one issue before you start the next one.

1. Do steps 1 to 8 of the `work-on-issue` skill. Do the live test in step 7 after the pull request is open.
2. Commit, push and open the pull request.
3. Run each new method with live data. If a result is empty, try a different input that can have data. If it stays empty, it is a pass. An error is a pass only if you know the cause and write it in `docs/limitations.md`.
4. Find the limits, for example the maximum date range. Compare them with the Garmin documentation. Add them to `docs/limitations.md`.
5. Write the result of the live test in a comment on the pull request. Do not write the user's values.
6. When the live test and the Tests workflow pass, squash-merge the pull request. Then update `main`.

If an issue does not pass, keep its pull request open, write the problem down and continue with the next issue. If a rule of `main` blocks the merge, stop and tell the user. Do not go around the rule.

## Open questions

Do not stop for a question that can wait. Add it to `OPEN_QUESTIONS.md` immediately: the issue number, the problem, and your recommendation. Git ignores this file. Do not write personal data in it.

## End

1. Tell the user the result of each issue, and show all the open questions.
2. Close each question: the user answers it, or you create a GitHub issue for it.
3. Delete `OPEN_QUESTIONS.md` when all its questions are closed. The session is not complete while this file exists.
