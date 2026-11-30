# TODO App: UI Test Automation with pytest, Selenium and GitHub Actions

![Tests](https://github.com/zainabjalali73-rgb/TODO_App/actions/workflows/tests.yml/badge.svg)

This project adds an automated test suite to an existing Flask web application.
The application is **not our own work**: it is the TODO app by Aniruddh-0701
(https://github.com/Aniruddh-0701/TODO_App). We did not change the app itself.
Everything we added is test code, a CI workflow and this documentation.

**Team:** Zainab Jalali and Samavia

## What the app does

Users can register, log in, reset a forgotten password, and manage a personal
task list (add, mark as done or pending, delete, update).

## Tools used

- Python
- pytest (test runner)
- Selenium WebDriver (browser automation, Chrome)
- Git and GitHub (version control, issues, pull requests)
- GitHub Actions (automatic test runs)

## Project structure

```
TODO_App/
├── app.py, _pass.py, templates/, static/   # the original application
├── conftest.py                  # shared pytest fixtures
├── pages/                       # Page Object Model classes
│   ├── base_page.py             # explicit-wait helpers used by all pages
│   ├── login_page.py
│   ├── register_page.py
│   ├── tasks_page.py
│   └── reset_password_page.py
├── tests/
│   ├── unit/
│   │   └── test_pass_helpers.py # password hashing and Validator tests
│   └── ui/
│       ├── test_smoke.py        # login reaches the tasks page
│       ├── test_login.py
│       ├── test_register.py
│       └── test_tasks.py
├── requirements-test.txt
└── .github/workflows/tests.yml  # CI workflow
```

## Design

- **Page Object Model:** each page has a class holding its locators and actions.
  Tests only call those methods and make the assertions.
- **Explicit waits:** all waiting goes through `WebDriverWait` in `BasePage`.
  The tests never use `time.sleep()`.
- **Fixtures** (in `conftest.py`):
  - `live_server` starts the Flask app on port 5001 for the whole test run.
  - `driver` opens a fresh Chrome window for each test and closes it afterwards.
    It runs headless when `HEADLESS=1` or when running in CI.
  - `test_user` creates a unique valid user for each test and removes it afterwards.

## Setup

You need Python 3.10 or newer, Git and Google Chrome.

```
git clone https://github.com/zainabjalali73-rgb/TODO_App
cd TODO_App
python -m venv venv
venv\Scripts\activate
pip install -r requirements-test.txt
```

On Mac or Linux, activate the environment with `source venv/bin/activate`.

## Running the tests

```
pytest -v                    # everything
pytest tests/unit -v         # unit tests only (no browser)
pytest tests/ui -v           # Selenium UI tests only
```

To run Chrome without a visible window, set `HEADLESS=1` first
(PowerShell: `$env:HEADLESS="1"`).

If Windows blocks `pytest.exe` (Application Control policy), use
`python -m pytest -v` instead.

## What is tested

| Area | File | Tests |
|---|---|---|
| Unit: hashing and validation | `tests/unit/test_pass_helpers.py` | 38 |
| UI: smoke | `tests/ui/test_smoke.py` | 1 |
| UI: login | `tests/ui/test_login.py` | 7 |
| UI: registration | `tests/ui/test_register.py` | 5 |
| UI: tasks | `tests/ui/test_tasks.py` | 6 |
| **Total** | | **57** |

Unit tests include positive, negative and boundary cases (empty strings,
missing required characters, disallowed characters).
UI tests check visible results: flash messages, JavaScript alerts, page
content and URLs.

## Continuous integration

The workflow in `.github/workflows/tests.yml` runs the whole suite on every
push and every pull request to `master`, including after a merge.

## Team workflow

- Work was split into GitHub Issues and assigned to one of us.
- Every change was made on its own branch and merged through a pull request
  that the other team member reviewed.

## Known behaviour of the app

While writing the tests we noticed some quirks in the original app. We tested
the behaviour as it is and did not change the app.

- A wrong password shows two messages at once ("InCorrect Username or Password"
  and "User does not exist").
- The registration page shows "Duplicate entry" for any database error, not
  only for real duplicates.
- Invalid names are caught by a JavaScript alert in the browser before the
  server sees them.