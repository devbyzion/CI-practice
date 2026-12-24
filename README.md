# CI-practice

[![CI](https://github.com/devbyzion/CI-practice/actions/workflows/ci.yml/badge.svg)](https://github.com/devbyzion/CI-practice/actions/workflows/ci.yml)

A hands-on project for learning CI/CD (automatically checking, testing and deploying code) with GitHub Actions.

The app is a four-function Python calculator, kept small on purpose. The pipeline around it is the real project.

## How the pipeline works

```mermaid
flowchart LR
    A[Push or pull request] --> B[Lint job]
    A --> C[Test job]
    B --> D{Both passed, on main?}
    C --> D
    D -->|Yes| E[Deploy job]
    D -->|No| F[No deploy]
```

| Job | What it does |
| --- | --- |
| **Lint** | Checks style and formatting (Ruff) and types (mypy), and scans dependencies for known security issues (pip-audit) |
| **Test** | Runs the tests on Ubuntu and Windows with Python 3.10, 3.11 and 3.12, so 6 combinations |
| **Deploy** | Runs only on `main`, and only if lint and test both pass. It's a placeholder for now and prints a message |

It runs on every push and pull request, every Monday at 08:00 SAST, and on demand.

## What else is in it

- **Readable test reports:** `report_sum.py` turns the raw test results into a summary table with code coverage, shown on each run's page.
- **Reusable setup:** the Python setup steps live in one [composite action](.github/actions/setup/action.yml), so the jobs don't repeat them.
- **Faster runs:** dependencies are cached, and a new push cancels the older run on the same branch.
- **Safe secrets:** sensitive values come from GitHub's encrypted secrets, not the code.

## Decisions I made

- **Ruff instead of flake8 and black.** One tool now handles both style checks and formatting.
- **No macOS runners.** I tried them, but they took too long for a project this size.
- **One shared setup action.** Lint and test were repeating the same steps, so I moved them into one place.
- **Changes go through pull requests.** Each new feature gets its own branch, and the pipeline checks it before I merge.

## Run it yourself

You need Python 3.10 or newer.

```bash
git clone https://github.com/devbyzion/CI-practice.git
cd CI-practice
pip install -r requirements.txt
```

Run the tests and print the report:

```bash
pytest --cov=calc --cov-report=xml --junitxml=report.xml
python report_sum.py
```

Run the same checks as the lint job:

```bash
ruff check .
ruff format --check .
mypy calc.py
pip-audit
```

## Next steps

- [ ] Replace the placeholder with a real deployment to a cloud server
- [ ] Build the same pipeline in Jenkins
