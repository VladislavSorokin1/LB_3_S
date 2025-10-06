
# Lab 3 — CI/CD with GitHub Actions (Python)

This is a minimal Python project (calculator) with tests and a CI workflow.

## Structure
```
.
├─ calculator.py
├─ test_calculator.py
├─ requirements.txt
├─ .gitignore
├─ .github/
│   └─ workflows/
│       └─ ci.yml
└─ README.md
```

## Local run
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
```

## GitHub Actions
The workflow runs on every push and pull request, installs dependencies, and executes `pytest`.

## Quick start (web UI)
1. Create a new GitHub repository (Public or Private).
2. Upload all files from this folder, preserving the structure (especially `.github/workflows/ci.yml`).
3. Commit changes. Open the **Actions** tab to watch the pipeline.

## Quick start (Git)
```bash
git init
git add .
git commit -m "Lab 3: calculator + CI"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```
