# DevCheck – Developer Environment Diagnostics Tool

## Project Overview

DevCheck is a Python-based command-line application that checks the health of a developer's system environment. It identifies missing developer tools, checks available disk space, verifies environment variables, and generates system health reports.

## Features

- Checks installed Python version.
- Monitors available disk space.
- Verifies required environment variables.
- Detects installed developer tools such as Git, Java, Node.js, npm and Python.
- Generates human-readable reports.
- Generates structured JSON reports.
- Saves reports to files.
- Provides useful exit codes.
- Supports configurable system checks through JSON configuration.
- Includes automated unit tests.

## Technologies Used

- Python 3
- JSON
- argparse
- pytest
- setuptools

## Project Structure

```text
cli-diagnostics-tool/
│
├── config/
│   └── config.json
│
├── reports/
│   ├── report.json
│   └── report.txt
│
├── src/
│   └── devcheck/
│       ├── __init__.py
│       ├── cli.py
│       └── diagnostics.py
│
├── tests/
│   └── test_diagnostics.py
│
├── pyproject.toml
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd cli-diagnostics-tool
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install the project

```bash
python -m pip install -e .
```

## Configuration

Edit `config/config.json`:

```json
{
    "required_tools": [
        "git",
        "python",
        "java",
        "node",
        "npm"
    ],
    "required_env": [
        "PATH",
        "USERPROFILE"
    ],
    "minimum_disk_gb": 1
}
```

## Usage

### Display system report

```bash
devcheck
```

### Display help

```bash
devcheck --help
```

### Generate JSON report

```bash
devcheck --format json
```

### Save text report

```bash
devcheck --format text --output reports/report.txt
```

### Save JSON report

```bash
devcheck --format json --output reports/report.json
```

### Specify a custom configuration

```bash
devcheck --config config/config.json
```

## Sample Output

```text
===== DEVCHECK SYSTEM REPORT =====
System: Windows
Python: 3.13.7
Free Disk Space: 129.77 GB

ENVIRONMENT VARIABLES:
PATH: OK
USERPROFILE: OK

DEVELOPER TOOLS:
git: OK
java: MISSING
node: OK
npm: OK
python: OK

Overall Status: ISSUES_FOUND
```

## Running Unit Tests

Install pytest:

```bash
python -m pip install pytest
```

Run tests:

```bash
python -m pytest -v
```

### Test Cases

1. Successful system diagnostics.
2. Missing developer dependency.
3. Malformed configuration file.

## Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | All checks passed |
| 1 | System issues detected |
| 2 | Configuration or system error |

## Future Enhancements

- Add memory and CPU monitoring.
- Support more developer tools.
- Generate HTML reports.
- Add automated system recommendations.
- Support Linux and macOS-specific environment checks.

## Author

Developed as a Python Software Engineering project.

## License

This project is available for educational and learning purposes.
