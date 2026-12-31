# garminconnect-for-agents

This project gives LLM agents and scripts read-only access to Garmin Connect data. It is a command line **proxy for an existing library**, [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) by cyberjunky, with a few small metrics on top.

The library does all the work with Garmin Connect: the sign-in, the tokens, the requests and the responses. This project does not replace it, copy it or connect to Garmin in a different way. The `call` command is a pure proxy: it passes a call to the library and prints the result without changes. This project adds only these parts:

- **A read-only proxy.** The commands call the library through a small proxy. The proxy passes a fixed list of read methods to the library and refuses all other methods. Thus, a command cannot change data in your Garmin account.
- **JSON output**, so that scripts and LLM agents can read the results.
- **Fixed exit codes**, so that a caller knows why a command failed.
- **A few custom metrics.** The `metrics` command uses the proxy to read data and gives a short result. It does not change the results of the proxy.

To teach an LLM agent how to use this command, install the [garmin-connect skill](https://github.com/Escoto/python-garminconnect-skill). It is a guide and contains no code.

This project is not affiliated with Garmin or with python-garminconnect.

## Status of this project

This is an early version. You can sign in, check the saved login, and read activities, daily health, performance metrics and body composition. The next step is to permit more read methods of the library.

| Command | Available |
|---|---|
| `login`, `logout`, `status` | Yes |
| `methods`, `call` | Yes, for the methods that the `methods` command prints |
| `metrics` | Yes, five metrics |

The [status page](https://github.com/Escoto/garminconnect-for-agents/blob/main/docs/status.html) lists each method of the library, the open issues and the TODO list. GitHub shows the source of this page. To read the page, open the file in a browser.

## Install

You need Python 3.12 or newer. Install the package in a virtual environment:

```text
pip install garminconnect-for-agents
```

This also installs the `garminconnect` library. If you use [uv](https://docs.astral.sh/uv/), you can run a command without an installation:

```text
uvx garminconnect-for-agents status
```

## Use

Sign in one time. Run this command yourself in a terminal. It asks for your email, your password and, if necessary, an MFA code:

```text
garminconnect-for-agents login
```

Then check the saved login:

```text
garminconnect-for-agents status
```

```json
{"logged_in": true, "token_writable": true, "unit_system": "metric", "time_zone": "Europe/Madrid", "today": "2026-01-02"}
```

The library saves the login in `~/.garminconnect/garmin_tokens.json`. The CLI does not save your password.

| Command | What it does |
|---|---|
| `login` | Sign in and save the login. |
| `login --replace` | Sign in again. If the sign-in fails, the old login stays. |
| `logout` | Delete the saved login from this computer. This does not cancel the login at Garmin. |
| `status` | Check the saved login. |
| `methods` | List the library methods that `call` can use. |
| `call METHOD [ARG ...]` | Call one library method and print its result. |
| `metrics METRIC [ARG ...]` | Calculate one [custom metric](#custom-metrics). |

Run `login` and `logout` yourself. They stop if there is no interactive terminal, so that an LLM agent does not run them by accident.

To read data, give `call` the name of a library method and its arguments:

```text
garminconnect-for-agents call get_activities 0 5
garminconnect-for-agents call get_activities_by_date 2026-01-01 2026-01-31 running
garminconnect-for-agents call get_activity 12345678901
```

- Give the arguments in the order of the library. The [status page](https://github.com/Escoto/garminconnect-for-agents/blob/main/docs/status.html) lists them. Square brackets show an optional argument.
- Write a boolean as `true` or `false`.
- Write a list as JSON, for example `'["running", "cycling"]'` for `activity_types` of `get_available_metrics`.
- `call` does not accept arguments that the library accepts only by name, for example `metrics` of `get_training_load_activities`.
- Some methods have limits, for example a maximum date range. Refer to the [known limitations](https://github.com/Escoto/garminconnect-for-agents/blob/main/docs/limitations.md).
- The output has the field names and units of the library.

| Exit code | Meaning |
|---|---|
| 0 | The command was successful. |
| 2 | The arguments are incorrect, `call` does not permit the method, or `login` or `logout` has no interactive terminal. |
| 4 | There is no saved login, Garmin rejected the login, or `login` found a saved login. |
| 5 | Garmin is limiting requests. Try again later. |
| 6 | Garmin is unreachable, the query failed, or another query is using the login. |

If a command fails, stdout is empty and stderr has one short message. For exit code 6, these messages tell the caller if it can try again:

| Message | Try again |
|---|---|
| `Garmin is unreachable or sent no data. Try again later.` | Yes |
| `Garmin has a server error. Try again later.` | Yes |
| `Garmin has no data for this request. Do not try again.` | No |
| `Garmin refused the request. Do not try again with the same arguments.` | No |
| `Another command is using the login. Try again shortly.` | Yes |

Other messages for exit code 6 do not tell this, for example `All sources failed.` from a metric. In that case, try again one time at most.

## Custom metrics

`call` prints the data of the library without changes. `metrics` uses the same saved login and read methods, but it selects fields, changes units and calculates values.

| Command | Result |
|---|---|
| `garminconnect-for-agents metrics activities START [END]` | One row for each activity, oldest first. |
| `garminconnect-for-agents metrics activity ID` | The laps of one activity and the seconds in each heart rate and power zone. |
| `garminconnect-for-agents metrics recovery START [END]` | One row for each day: HRV, resting heart rate, sleep, readiness, body battery and stress. |
| `garminconnect-for-agents metrics baseline START END` | The mean and the number of measured days for each recovery value. |
| `garminconnect-for-agents metrics performance [DAY]` | VO2 max and race times. Without a day, it gives the latest values. |

- Write a date as `YYYY-MM-DD`. If you do not give END, the metric uses only START.
- The field names show the unit, for example `duration_min`, `distance_km` and `sleep_hours`.
- `null` means that there is no value. It does not mean zero. If `errors` lists the source of the value, the query failed. If not, Garmin has no value.
- `errors` lists each source that failed. The other values are still correct. If all sources fail, the exit code is 6.
- `morning_readiness` is the value after the user wakes up. `readiness` is the latest value of the day. If there is no morning value, `morning_readiness` is `null`.
- `vo2_max` is the newest value on or before the day, with its date and its sport. If you give a day, the metric looks back 90 days.
- If an activity is not valid, `activities` does not include it and writes a warning to stderr.

## Development

The project uses [Poetry](https://python-poetry.org/) and [pytest](https://pytest.org/).

```text
poetry install
poetry run pytest
```

The tests run offline. They do not use a Garmin account. Each source file has a test file with the same name, for example `proxy.py` and `test_proxy.py`. Only the `__init__.py` files and `__main__.py` do not have one.

## Report a problem

- **Sign-in, missing data or changed Garmin responses:** [python-garminconnect issues](https://github.com/cyberjunky/python-garminconnect/issues).
- **Commands, output or exit codes:** [issues for this repository](https://github.com/Escoto/garminconnect-for-agents/issues).

## License

MIT. See [LICENSE](https://github.com/Escoto/garminconnect-for-agents/blob/main/LICENSE). python-garminconnect also has the MIT license.
