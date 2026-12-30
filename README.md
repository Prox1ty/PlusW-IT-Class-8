# Flask CI Pipeline with Jenkins

LinkedIn Post: https://lnkd.in/p/dgPSYxtw

The Class 8 final project of the Plus W IT training course: a small Flask app that Jenkins installs and tests automatically on every push to GitHub.

## How it works

```
git push → GitHub webhook → Jenkins → Checkout → Install → Test → Clean workspace
```

| Stage | What it does |
|---|---|
| Checkout | Fetches the code with `checkout scm` |
| Install | Creates a Python virtual environment and installs `requirements.txt` |
| Test | Runs `pytest` inside that environment |
| post (always) | Cleans the workspace with `cleanWs()` |

The pipeline is written in Declarative syntax in the [`Jenkinsfile`](Jenkinsfile). It covers CI only: it does not build the Docker image or deploy the app.

## Project files

| File | Purpose |
|---|---|
| `app.py` | Flask app with a single `/` route |
| `test_app.py` | Checks that `/` returns status 200 |
| `requirements.txt` | Flask and pytest |
| `Dockerfile` | Builds an image of the app (not used by the pipeline) |
| `Jenkinsfile` | The CI pipeline |

## Results

A build started automatically by a GitHub push:

![Jenkins build #2 started by a GitHub push](screenshots/build-triggered-by-push.png)

The first successful build, started by hand:

![First successful Jenkins build](screenshots/first-green-build.png)

## Study notes

Part of my Obsidian notes from learning Declarative syntax. This practice example uses a parameter and a `when` condition, so it differs from the project's `Jenkinsfile`.

![Obsidian notes on the when condition](screenshots/obsidian-notes.png)

## Setup

1. On an Ubuntu server, install Java 21, Jenkins (with the suggested plugins), Git and `python3-venv`.
2. In Jenkins, create a **Pipeline** job and choose **Pipeline script from SCM**. Select Git, enter this repository's URL, set the branch to `*/main` and the script path to `Jenkinsfile`.
3. Enable **GitHub hook trigger for GITScm polling**.
4. In GitHub, add a webhook to `http://<jenkins-server>:8080/github-webhook/` with content type `application/json`, for push events.
5. Allow GitHub's webhook IP ranges (listed under `hooks` at https://api.github.com/meta) to reach port 8080.

## Running locally

```bash
python3 -m venv venv
. venv/bin/activate
pip install -r requirements.txt
pytest
python app.py
```

Then open `http://localhost:5000`.

## Lessons learned

- On a 1 GB instance (`t3.micro`), adding swap gives Jenkins some breathing room.
- Jenkins took its node offline because free temporary space was below the 1 GiB threshold. Lowering the monitor's threshold brought it back.
- Each `sh` step starts a new shell, so the virtual environment has to be activated again in the `Test` stage.
