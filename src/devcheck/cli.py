
import argparse
import json
import sys
from pathlib import Path

from devcheck.diagnostics import generate_report


def main():
    parser = argparse.ArgumentParser(
        description="DevCheck - Developer Environment Diagnostics Tool"
    )

    parser.add_argument(
        "--config",
        default="config/config.json",
        help="Configuration file path"
    )

    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Report format"
    )

    parser.add_argument(
        "--output",
        help="Save report to a file"
    )

    args = parser.parse_args()

    try:
        report = generate_report(args.config)

    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    if args.format == "json":
        output = json.dumps(report, indent=4, sort_keys=True)

    else:
        output = (
            "===== DEVCHECK SYSTEM REPORT =====\n"
            f"System: {report['system']}\n"
            f"Python: {report['python']['version']}\n"
            f"Free Disk Space: {report['disk']['free_gb']} GB\n"
        )

        output += "\nENVIRONMENT VARIABLES:\n"

        for name, status in report["environment_variables"].items():
            output += f"{name}: {'OK' if status else 'MISSING'}\n"

        output += "\nDEVELOPER TOOLS:\n"

        for name, status in report["developer_tools"].items():
            output += f"{name}: {'OK' if status else 'MISSING'}\n"

        output += f"\nOverall Status: {report['overall_status']}"

    print(output)

    if args.output:
        Path(args.output).write_text(
            output + "\n",
            encoding="utf-8"
        )

    return 0 if report["overall_status"] == "HEALTHY" else 1


if __name__ == "__main__":
    sys.exit(main())
