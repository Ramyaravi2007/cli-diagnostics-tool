
import json
from devcheck.diagnostics import generate_report


def create_config(tmp_path, tools=None, env=None):
    config = {
        "required_tools": tools if tools is not None else ["git"],
        "required_env": env if env is not None else ["PATH"],
        "minimum_disk_gb": 1
    }

    path = tmp_path / "config.json"
    path.write_text(json.dumps(config), encoding="utf-8")
    return path


def test_success(monkeypatch, tmp_path):
    config = create_config(tmp_path)

    monkeypatch.setenv("PATH", "test-path")

    monkeypatch.setattr(
        "devcheck.diagnostics.shutil.which",
        lambda tool: "C:/tools/" + tool
    )

    monkeypatch.setattr(
        "devcheck.diagnostics.check_disk",
        lambda minimum: {"free_gb": 10, "status": True}
    )

    report = generate_report(str(config))

    assert report["overall_status"] == "HEALTHY"


def test_missing_dependency(monkeypatch, tmp_path):
    config = create_config(tmp_path, tools=["git", "java"])

    monkeypatch.setenv("PATH", "test-path")

    monkeypatch.setattr(
        "devcheck.diagnostics.shutil.which",
        lambda tool: "C:/tools/git" if tool == "git" else None
    )

    monkeypatch.setattr(
        "devcheck.diagnostics.check_disk",
        lambda minimum: {"free_gb": 10, "status": True}
    )

    report = generate_report(str(config))

    assert report["developer_tools"]["java"] is False
    assert report["overall_status"] == "ISSUES_FOUND"


def test_malformed_configuration(tmp_path):
    config = tmp_path / "bad.json"
    config.write_text("{invalid json", encoding="utf-8")

    try:
        generate_report(str(config))
        assert False, "Expected JSON error"
    except json.JSONDecodeError:
        assert True
