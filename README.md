# python-garminconnect-cli

This project is a command line **wrapper around an existing library**: [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) by cyberjunky.

The library does all the work with Garmin Connect: the sign-in, the tokens, the requests and the responses. This project does not replace it, copy it or connect to Garmin in a different way. It is a pure proxy: it passes a call to the library and prints the result without changes. It adds only a small command line interface:

- **A read-only proxy.** The commands call the library through a small proxy. The proxy passes a fixed list of read methods to the library and refuses all other methods. Thus, a command cannot change data in your Garmin account.
- **JSON output**, so that scripts and LLM agents can read the results.
- **Fixed exit codes**, so that a caller knows why a command failed.

This project is not affiliated with Garmin or with python-garminconnect.

## Status of this project

This is an early version. You can sign in, check the saved login, and read activities, daily health, performance metrics and body composition. The next step is to permit more read methods of the library.

| Command | Available |
|---|---|
| `login`, `logout`, `status` | Yes |
| `methods`, `get` | Yes, for the methods that the `methods` command prints |

The [status page](docs/status.html) lists each method of the library, the open issues and the TODO list. GitHub shows the source of this page. To read the page, open the file in a browser.

## Install

You need Python 3.12 or newer. The package is not on PyPI. Install it from GitHub in a virtual environment:

```text
pip install git+https://github.com/Escoto/python-garminconnect-cli.git
```

This also installs the `garminconnect` library.

## Use

Sign in one time. Run this command yourself in a terminal. It asks for your email, your password and, if necessary, an MFA code:

```text
garminconnect-cli login
```

Then check the saved login:

```text
garminconnect-cli status
```

```json
{"logged_in": true, "token_writable": true, "unit_system": "metric", "time_zone": "Europe/Madrid", "today": "2026-01-02"}
```

The library saves the login in `~/.garminconnect/garmin_tokens.json`. The CLI does not save your password. The [garmin-connect skill](https://github.com/Escoto/python-garminconnect-skill) uses the same login.

| Command | What it does |
|---|---|
| `login` | Sign in and save the login. |
| `login --replace` | Sign in again. If the sign-in fails, the old login stays. |
| `logout` | Delete the saved login from this computer. This does not cancel the login at Garmin. |
| `status` | Check the saved login. |
| `methods` | List the library methods that `get` can call. |
| `get METHOD [ARG ...]` | Call one library method and print its result. |

Run `login` and `logout` yourself. They stop if there is no interactive terminal, so that an LLM agent does not run them by accident.

To read data, give `get` the name of a library method and its arguments:

```text
garminconnect-cli get get_activities 0 5
garminconnect-cli get get_activities_by_date 2026-01-01 2026-01-31 running
garminconnect-cli get get_activity 12345678901
```

- Give the arguments in the order of the library. The [status page](docs/status.html) lists them. Square brackets show an optional argument.
- Write a boolean as `true` or `false`.
- `get` does not accept arguments that the library accepts only by name, for example `metrics` of `get_training_load_activities`.
- The output has the field names and units of the library.

| Exit code | Meaning |
|---|---|
| 0 | The command was successful. |
| 2 | The arguments are incorrect, or `get` does not permit the method. |
| 4 | There is no saved login, Garmin rejected the login, or `login` found a saved login. |
| 5 | Garmin is limiting requests. Try again later. |
| 6 | Garmin is unreachable, the query failed, or another query is using the login. |

If a command fails, stdout is empty and stderr has one short message. For exit code 6, the message of a failed query tells the caller if it can try again:

| Message | Try again |
|---|---|
| `Garmin is unreachable or sent no data. Try again later.` | Yes |
| `Garmin has a server error. Try again later.` | Yes |
| `Garmin has no data for this request. Do not try again.` | No |
| `Garmin refused the request. Do not try again with the same arguments.` | No |

## Development

The project uses [Poetry](https://python-poetry.org/) and [pytest](https://pytest.org/).

```text
poetry install
poetry run pytest
```

The tests run offline. They do not use a Garmin account. Each source file has a test file with the same name, for example `proxy.py` and `test_proxy.py`.

## Report a problem

- **Sign-in, missing data or changed Garmin responses:** [python-garminconnect issues](https://github.com/cyberjunky/python-garminconnect/issues).
- **Commands, output or exit codes:** [issues for this repository](https://github.com/Escoto/python-garminconnect-cli/issues).

## License

MIT. See [LICENSE](LICENSE). python-garminconnect also has the MIT license.
