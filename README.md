# demo-test-project

This is a minimal, senior-ready skeleton for a mixed API + UI test automation framework using Pytest.


### Highlights
- **Retries**: urllib3-backed client retries for API; action-level retries for UI (with explicit waits).
- **Logging**: single root configuration; namespaced loggers per test.
- **CI/CD**: Jenkinsfile with install → test → report steps; xdist-enabled parallel runs.
- **Config**: `--base-url` CLI arg; session-scoped clients/drivers.


### Quickstart
```bash
python -m venv .venv && source .venv/bin/activate # (Windows: .venv\\Scripts\\activate)
pip install -r requirements.txt
pytest -q -n auto --base-url=https://reqres.in/api
# For UI example (requires Chrome installed):
pytest -q tests/ui/test_login.py