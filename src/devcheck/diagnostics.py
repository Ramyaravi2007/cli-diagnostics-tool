
import os
import json
import shutil
import platform


def load_config(config_path):
    """Load and validate the JSON configuration file."""

    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

    if not isinstance(config, dict):
        raise ValueError("Configuration must be a JSON object")

    if not isinstance(config.get("required_tools"), list):
        raise ValueError("required_tools must be a list")

    if not isinstance(config.get("required_env"), list):
        raise ValueError("required_env must be a list")

    minimum = config.get("minimum_disk_gb", 1)

    if (
        isinstance(minimum, bool)
        or not isinstance(minimum, (int, float))
        or minimum < 0
    ):
        raise ValueError("minimum_disk_gb must be a non-negative number")

    return config


def check_python():
    """Check installed Python version."""

    return {
        "version": platform.python_version(),
        "status": True
    }


def check_disk(minimum_gb):
    """Check available disk space."""

    total, used, free = shutil.disk_usage(os.getcwd())

    free_gb = round(free / (1024 ** 3), 2)

    return {
        "free_gb": free_gb,
        "status": free_gb >= minimum_gb
    }


def check_environment(required_env):
    """Check required environment variables."""

    results = {}

    for variable in sorted(required_env):
        results[variable] = variable in os.environ

    return results


def check_tools(required_tools):
    """Check installed developer tools."""

    results = {}

    for tool in sorted(required_tools):
        results[tool] = shutil.which(tool) is not None

    return results


def generate_report(config_path):
    """Generate the complete system diagnostics report."""

    config = load_config(config_path)

    python = check_python()

    disk = check_disk(
        config.get("minimum_disk_gb", 1)
    )

    environment = check_environment(
        config["required_env"]
    )

    tools = check_tools(
        config["required_tools"]
    )

    healthy = (
        disk["status"]
        and all(environment.values())
        and all(tools.values())
    )

    report = {
        "system": platform.system(),
        "python": python,
        "disk": disk,
        "environment_variables": environment,
        "developer_tools": tools,
        "overall_status": (
            "HEALTHY" if healthy else "ISSUES_FOUND"
        )
    }

    return report
