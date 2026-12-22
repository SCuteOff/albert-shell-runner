# Contributing

Contributions are welcome. Keep changes small, focused, and aligned with the repository's minimal dependency philosophy.

## Requirements

- Python 3.10+
- Albert with Python Plugin Interface `5.0` (`md_iid = "5.0"`) for runtime testing on Linux
- `pytest` and `ruff` for local checks (no Albert installation required)

## Development Setup

```bash
git clone https://github.com/SCuteOff/albert-shell-runner.git
cd albert-shell-runner
python -m pip install pytest ruff
```

## Checks Before Opening a Pull Request

Run all CI checks locally:

```bash
ruff check .
ruff format --check .
pytest -v
```

Keep pure logic in `core.py` (alias parsing, terminal/editor detection, query resolution, process launching) and Albert Interface `5.0` bindings in `__init__.py` (`GeneratorQueryHandler`, `configWidget`, sibling `core` loader) so unit tests stay independent of the Albert runtime.

## Reporting Bugs

Open an issue at <https://github.com/SCuteOff/albert-shell-runner/issues> including:

- Steps to reproduce
- Expected vs. actual behavior
- Linux distribution, desktop environment, and terminal emulator
- Albert version (`albert --version`) and Python version

## Pull Requests

1. Fork the repository and create a branch from `main`.
2. Make focused changes with tests covering new or changed behavior.
3. Ensure `ruff check .`, `ruff format --check .`, and `pytest -v` pass.
4. Open a pull request describing the change and how you tested it.
