"""Kiem tra cau hinh deploy: tranh loi chi phat hien khi merge len main."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def test_ci_smoke_runs_on_main_develop_and_pr():
    ci = read(".github/workflows/ci.yml")
    assert "workflow_call" in ci
    for ref in ("refs/heads/main", "refs/heads/develop"):
        assert ref in ci


def test_cd_main_trigger_and_deploy_gate_use_same_inputs():
    cd = read(".github/workflows/cd.yml")
    # CD chay sau CI pass (workflow_run), khong phai push truc tiep.
    assert "workflow_run" in cd
    assert "workflows: [CI]" in cd
    assert "workflow_run.conclusion" in cd
    for branch in ("main", "develop"):
        assert branch in cd
    # Khong de deploy tu dong skip am tham khi thieu secret/variable.
    for required in ("VPS_HOST", "VPS_USER", "VPS_SSH_KEY", "VITE_API_URL"):
        assert required in cd
    assert "fail" in cd.lower()
    # Deploy phai dung dung SHA/branch cua CI run, khong dung github.sha/ref lech.
    assert "workflow_run.head_sha" in cd
    assert "workflow_run.head_branch" in cd
    assert "DEPLOY_SHA" in cd


def test_deploy_script_and_compose_ports_are_consistent():
    script = read("scripts/deploy.sh")
    compose = read("docker-compose.yml")
    assert "BACKEND_IMAGE" in script and "FRONTEND_IMAGE" in script
    assert "BACKEND_PORT" in compose and "FRONTEND_PORT" in compose
    assert re.search(r"healthcheck:\s*\n\s*test:", compose), "compose thieu healthcheck"


def test_backend_healthcheck_reports_config_db_and_migration():
    healthcheck = read("backend/healthcheck.py")
    for marker in ("SECRET_KEY", "alembic_version", "UPLOAD_DIR", "SELECT 1"):
        assert marker in healthcheck


def test_single_alembic_chain_is_preserved():
    versions = sorted((ROOT / "backend/alembic/versions").glob("*.py"))
    assert len(versions) == 5
    previous = None
    for path in versions:
        text = path.read_text(encoding="utf-8")
        number = path.name.split("_")[0]
        assert f'revision = "{number}"' in text
        if previous is None:
            assert "down_revision = None" in text
        else:
            assert f'down_revision = "{previous}"' in text
        previous = number
