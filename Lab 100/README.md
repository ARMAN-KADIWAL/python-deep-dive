# Lab 100 · Task manager

A Flask application for keeping a personal task list. Register an account, add a task with a priority, then change its status from pending to in progress or completed. Each task belongs to the account that created it.

![Signed-in task manager with an add-task form and three sample tasks](docs/task-dashboard.png)

*Local run with a demo account and three sample tasks.*

## Run locally

From the repository root, use Python 3.12 to create an environment for this lab.

**Linux or macOS**

```bash
cd "Lab 100"
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest tests/ -q
.venv/bin/python -m src.app
```

**Windows PowerShell**

```powershell
cd "Lab 100"
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests/ -q
.\.venv\Scripts\python.exe -m src.app
```

Open [the local app](http://127.0.0.1:5000). Select **Register**, sign in and add a task. Change its status, reload the page and check that the selection persists. Register a second account to see an empty dashboard. Press Ctrl+C in the terminal to stop the app.

## Files

| Question | Where to look |
| --- | --- |
| How does a request reach the database? | The [application factory, routes and models](src/app.py) connect Flask, Flask-Login and SQLAlchemy. The [configuration](config.py) selects SQLite by default. |
| What does the browser send when a task changes? | The [dashboard template](templates/dashboard.html) submits new tasks through a form and sends status updates with JavaScript. |
| How does one user’s list stay separate? | The dashboard filters by user ID. The update and delete routes check the task owner. The [lifecycle tests](tests/test_task_lifecycle.py) exercise both accounts. |
| What happens on startup? | The module entry point creates the database tables and serves the app on loopback. The [deployment notes](docs/deployment.md) describe the separate WSGI entry point. |

## Verification status

The suite uses in-memory SQLite databases. It covers account registration, password hashing, login, task creation, updates, deletion and ownership. The capstone passed **11 tests with 97.58% line coverage** in the recorded checks. [Commands and results](../docs/VERIFICATION.md) · [GitHub Actions run](https://github.com/ARMAN-KADIWAL/python-deep-dive/actions/runs/46041721824).

The application factory and WSGI entry point were reconstructed from the earlier complete application where the supplied handout ended. [Architecture](docs/architecture.md) · [Requirements](docs/requirements.md) · [Lab catalog](../catalog/README.md).
