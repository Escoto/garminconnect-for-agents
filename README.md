# python-garminconnect-cli

This project is a command line **wrapper around an existing library**: [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) by cyberjunky.

The library does all the work with Garmin Connect: the sign-in, the tokens, the requests and the responses. This project does not replace it, copy it or connect to Garmin in a different way. It adds only a small command line interface:

- **A read-only proxy.** The commands call the library through a small proxy. The proxy passes a fixed list of read methods to the library and refuses all other methods. Thus, a command cannot change data in your Garmin account.
- **JSON output**, so that scripts and LLM agents can read the results.
- **Fixed exit codes**, so that a caller knows why a command failed.

This project is not affiliated with Garmin or with python-garminconnect.

## Status of this project

This is an early version. You can sign in and check the saved login. The other commands will come from the script in [python-garminconnect-skill](https://github.com/Escoto/python-garminconnect-skill). When they are complete, that skill will use this project instead of its own script.

| Command | Available |
|---|---|
| `login`, `logout`, `status` | Yes |
| `activities`, `activity`, `recovery`, `baseline`, `performance`, `get`, `methods` | Not yet |

[TODO.md](TODO.md) lists each method of the library and its status.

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

Run `login` and `logout` yourself. They stop if there is no interactive terminal, so that an LLM agent does not run them by accident.

| Exit code | Meaning |
|---|---|
| 0 | The command was successful. |
| 2 | The arguments are incorrect. |
| 4 | There is no saved login, Garmin rejected the login, or `login` found a saved login. |
| 5 | Garmin is limiting requests. Try again later. |
| 6 | Garmin is unreachable, the query failed, or another query is using the login. |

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
