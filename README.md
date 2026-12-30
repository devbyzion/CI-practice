# CI-practice

[![CI](https://github.com/devbyzion/CI-practice/actions/workflows/ci.yml/badge.svg)](https://github.com/devbyzion/CI-practice/actions/workflows/ci.yml)

A hands-on project for learning CI/CD (automatically checking, testing, building and releasing code) with GitHub Actions.

The app is a small four-function Python calculator that runs in the terminal. The pipeline around it is the real project.

## How the pipeline works

The main workflow (`ci.yml`) runs four jobs. Lint and test run first; once both pass, Docker builds the image, and Deploy runs too if the push is on `main`.

```mermaid
flowchart LR
    A[Push or pull request] --> B[Lint]
    A --> C[Test]
    B --> D{Lint and test passed?}
    C --> D
    D -->|No| F[Stop]
    D -->|Yes| G[Docker: build and push image]
    D -->|Yes, on main| E[Deploy]
```

| Job | What it does |
| --- | --- |
| **Lint** | Checks style and formatting (Ruff) and types (mypy), and scans dependencies for known security issues (pip-audit) |
| **Test** | Runs the tests on Ubuntu and Windows with Python 3.10, 3.11 and 3.12, so 6 combinations |
| **Deploy** | Runs only on `main`, and only if lint and test both pass. It's a placeholder for now and prints a confirmation |
| **Docker** | Builds the app into a container image and pushes it to GitHub's Container Registry (GHCR). Runs only after lint and test pass |

It runs on every push and pull request, every Monday at 08:00 SAST, and on demand.

## Releases

A separate workflow (`release.yml`) runs whenever I push a version tag (anything starting with `v`, like `v1.0`). It creates a GitHub Release with auto-generated notes, so each tagged version gets a proper changelog.

## The container image

The `Dockerfile` packages the app on top of a slim Python 3.12 base. The Docker job publishes it to:

```
ghcr.io/devbyzion/calc-app:latest
```

The image runs the test suite by default.

## What else is in it

- **Readable test reports:** `report_sum.py` turns the raw test results into a summary table with code coverage, shown on each run's page.
- **Reusable setup:** the Python setup steps live in one composite action, so the jobs don't repeat them.
- **Faster runs:** dependencies are cached, and a new push cancels the older run on the same branch.
- **Safe secrets:** sensitive values come from GitHub's encrypted secrets, not the code.
- **Automatic dependency updates:** Dependabot opens pull requests each week to bump Python packages and action versions.

## Decisions I made

- **Ruff instead of flake8 and black.** One tool now handles both style checks and formatting.
- **No macOS runners.** I tried them, but they took too long for a project this size.
- **One shared setup action.** Lint and test were repeating the same steps, so I moved them into one place.
- **Containerised the app.** Building and pushing an image on every run means the deploy step always has something real to ship.
- **Releases on tags.** Cutting a release is just pushing a `v` tag, with the notes written for me.
- **Changes go through pull requests.** Each new feature gets its own branch, and the pipeline checks it before I merge.

## Run it yourself

You need Python 3.10 or newer.

```
git clone https://github.com/devbyzion/CI-practice.git
cd CI-practice
pip install -r requirements.txt
```

Run the calculator:

```
python calc.py
```

Run the tests and print the report:

```
pytest --cov=calc --cov-report=xml --junitxml=report.xml
python report_sum.py
```

Run the same checks as the lint job:

```
ruff check .
ruff format --check .
mypy calc.py
pip-audit
```

Or run everything in the container:

```
docker build -t calc-app .
docker run --rm calc-app
```

## Next steps

- [ ] Replace the placeholder deploy with a real deployment to a cloud server
- [ ] Build the same pipeline in Jenkins
