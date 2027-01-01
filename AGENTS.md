# garminconnect-for-agents

A read-only command line proxy for the open-source library [python-garminconnect](https://github.com/cyberjunky/python-garminconnect). It prints JSON for scripts and LLM agents. The library does all the work with Garmin. Do not copy its code or connect to Garmin in a different way.

The core of this project is a pure proxy. A small `metrics` subpackage extends it with custom metrics. The instructions for agents that read Garmin data are in a different repository, [python-garminconnect-skill](https://github.com/Escoto/python-garminconnect-skill). Add functionality only when it is really required. The library already has most of the functionality.

## Where to find things

| Path | Contents |
|---|---|
| `docs/status.html` | The status page: all library methods, their scope and status, the issues and the TODO list. Read it before you add a method. |
| `docs/limitations.md` | The known limitations of the methods. Add each new limitation that you find. |
| [GitHub issues](https://github.com/Escoto/garminconnect-for-agents/issues) | The work, in parts that fit one branch. |
| `src/garminconnect_for_agents/cli.py` | The command line: arguments, output and exit. |
| `src/garminconnect_for_agents/commands.py` | One function for each command. |
| `src/garminconnect_for_agents/proxy.py` | The read-only proxy and `READS`, the list of permitted methods. |
| `src/garminconnect_for_agents/errors.py` | The exit codes and error messages. |
| `src/garminconnect_for_agents/session.py` | The saved login and its lock. |
| `src/garminconnect_for_agents/metrics/` | The custom metrics and the `metrics` command. |
| `tests/` | Offline tests. `conftest.py` has the fake client. |
| `.github/workflows/tests.yml` | Runs pytest on Ubuntu and Windows for each push. |
| `.github/workflows/publish.yml` | Publishes the package on PyPI for each version tag. |

## Design

A command calls the proxy. The proxy calls the library. The library calls Garmin.

- `ReadOnlyGarmin` is a standard protection proxy. It passes the calls in `READS` to the library and refuses all other calls.
- `open_session()` returns this proxy. Thus, a data command can only read.
- To permit a method, add its name to `READS`. Do not write a function for each library method.
- Print the result of the library without changes. Do not rename fields, convert units, combine calls or calculate values.
- Do not check the values of arguments or add limits. The library does these checks.
- `call` sends arguments by position. If the signature of the library method does not accept text for an argument, `call` reads the argument as JSON. Do not add conversion rules for one method.
- The exceptions are `login`, `logout`, `status` and the login lock. They protect the saved login or make the CLI usable.
- Only the metrics can change or combine data. Only `cli.py` imports the metrics. The proxy, the session and the other commands must not import or need them.
- Keep the code minimal. If you think that a different pattern is necessary, ask the user first.

## Metrics

A metric is a plain function. It gets data through the proxy, does its operation and returns the result:

```python
def new_metric(garmin, start, end):
    """Say in one sentence what the metric gives."""
    data = garmin.get_library_method(start, end)
    result = ...  # the operation
    return result
```

- Extend the library methods. Do not replace them. They stay available through `call`.
- The first argument is the proxy from `open_session()`. Thus, `READS` controls each call.
- To add the command, add the function to `METRICS` in `metrics/command.py`.
- Use `attempt()` if a metric has more than one source. It keeps the other data if one source fails.
- Return `None` for a missing value. Do not use zero or a different value in its place.
- Callers use the field names. Do not change them without a request from the user.
- Add a metric only when a caller needs it.

## Commands

```text
poetry install
poetry run pytest
poetry run garminconnect-for-agents status
```

If you work on Windows and Poetry is only in WSL, run these commands in WSL.

## Safety rules

1. **Scope:** only the sign-in and the reads. Do not add downloads, writes or raw requests (`connectapi`, `query_garmin_graphql`).
2. **Check the library source before you expose a method.** The name and the request type are not proof that a method only reads. For example, `schedule_training_plan` sends a GET request, but it changes the calendar.
3. **Use `READS` as the only list of permitted methods.** Do not permit a method because its name starts with `get_`.
4. **Credentials:** only the user runs `login` and `logout`. Do not run them, do not ask for a password or MFA code, and do not open files in `~/.garminconnect`.
5. **Private data:** do not commit tokens or real Garmin responses. Use made-up values in tests, issues and examples.
6. **Messages:** do not print library error text or the text that the user typed, because they can contain private data. Print a short message of our own.

## Code rules

- The package, the command and the repository have the name `garminconnect-for-agents`.
- Python 3.12 or newer. The only runtime dependency is `garminconnect`.
- Query results are JSON on stdout. Messages go to stderr.
- Exit codes: 0 success, 2 incorrect arguments, 4 no login or rejected login, 5 rate limit, 6 Garmin error or busy login.
- Open Garmin only through `open_session()`, because it holds the lock on the saved login. Only `login` and `logout` use the library client directly.
- Write the minimum code that the issue needs. Do not add options or layers for possible future use.
- Write a docstring for each module, class and function. Use one sentence. Add more only if the reader needs it.
- Commit text files with LF line endings.

## Test rules

- The test files have the same structure as the source files. For example, `src/garminconnect_for_agents/proxy.py` has `tests/test_proxy.py`. A subfolder in the source has the same subfolder in `tests/`.
- Each function has a test with its name, for example `test_describe` or `test_describe_hides_the_text`.
- Tests run offline. Use the `client`, `home` and `saved_login` fixtures. Do not use the real home folder.
- The fake client comes from the real class with `create_autospec`. Thus, a test fails if the library removes a method.

## Documentation rules

- Write all documentation in ASD-STE100 Simplified Technical English. This includes the README, this file, `docs/status.html`, docstrings and issues.
- Use short sentences, the active voice and one word for each thing.
- When a rule or requirement changes, update this file in the same branch.

## Release a version

Release a version only when the user asks. A version on PyPI is public, and you cannot use its number again.

1. Set `version` in `pyproject.toml`. Merge this change into `main`.
2. Make sure that the Tests workflow passes on `main`.
3. Add the tag `v<version>` to that commit and push the tag. The Publish workflow does the other steps.
4. Install the new version from PyPI and run `status`.

The workflow uses the trusted publisher of PyPI. Do not add a PyPI password or token to the repository. PyPI also shows the README, so use full links in it.

## Work on an issue

Use the `work-on-issue` skill. For two or more issues in a row, use the `work-on-issues` skill. Use one branch for each issue, with the name `issue-<number>-<short-name>`. Do not commit directly to `main` for issue work.
