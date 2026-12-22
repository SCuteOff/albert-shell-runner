# Terminal Albert Plugin

[![CI](https://github.com/SCuteOff/Terminal-Albert-plugin/actions/workflows/ci.yml/badge.svg)](https://github.com/SCuteOff/Terminal-Albert-plugin/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)

Run shell commands and saved shortcuts directly from the [Albert](https://albertlauncher.github.io/) launcher. Type `cmd ` followed by any command, and it opens in your terminal window automatically.

## Features

- **Run any command:** Type `cmd htop` or `cmd ls -la` straight from Albert.
- **Custom shortcuts (aliases):** Save long commands under short names in a simple JSON file.
- **Easy editing:** Type `cmd edit-aliases` to open your shortcuts file in your editor (`$VISUAL`, `$EDITOR`, `nano`, or `vi`).
- **Instant reload:** Changes to your alias file take effect on the next query without restarting Albert.
- **Automatic terminal detection:** Finds your installed terminal emulator automatically and shows a clear message if none is supported.

## Quick Installation

1. **Clone the repository and run the installer:**

   ```bash
   git clone https://github.com/SCuteOff/Terminal-Albert-plugin.git
   cd Terminal-Albert-plugin
   ./install.sh
   ```

   The installer copies the plugin files into `~/.local/share/albert/python/plugins/terminal` and creates a starter alias file at `~/.config/albert/terminal-aliases.json` if you do not already have one (respecting `$XDG_DATA_HOME` and `$XDG_CONFIG_HOME`). It is safe to run again when updating.

2. **Restart Albert:**

   ```bash
   pkill -x albert 2>/dev/null || true; nohup albert >/dev/null 2>&1 &
   ```

3. **Enable the plugin:**

   - Open **Albert Settings** (`Alt+,` or the gear icon).
   - Go to **Plugins** (or **Extensions**) -> **Python**.
   - Toggle **Terminal** on. The default trigger is `cmd `.

<details>
<summary>Manual installation (optional)</summary>

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/albert/python/plugins/terminal"
cp __init__.py core.py "${XDG_DATA_HOME:-$HOME/.local/share}/albert/python/plugins/terminal/"
```

</details>

## Usage

Open Albert and type `cmd ` followed by a command, a shortcut, or `edit-aliases`:

```text
cmd ls -la
cmd htop
cmd edit-aliases
cmd update
```

Commands start in your home folder (`~`). After a command finishes, the terminal stays open and displays `Press Enter to close...` so you can read the output.

## Custom Aliases

Shortcuts are stored in `~/.config/albert/terminal-aliases.json` as a simple list of `"name": "command"` pairs:

```json
{
  "update": "sudo apt update && sudo apt upgrade -y",
  "ll": "ls -lah --color=auto",
  "gs": "git status",
  "ports": "ss -tulpn"
}
```

- Run `cmd edit-aliases` to open this file directly in your editor (`$VISUAL`, then `$EDITOR`, falling back to `nano` or `vi`).
- Save the file and your updated aliases are ready the next time you use `cmd `.
- If the file is missing or has invalid JSON, the plugin skips loading it safely instead of crashing.

## Supported Terminals

The plugin automatically picks the first available terminal in this order:

| Priority | Terminal | Command checked |
| :--- | :--- | :--- |
| 1 | Ptyxis | `ptyxis` |
| 2 | GNOME Terminal | `gnome-terminal` |
| 3 | Konsole | `konsole` |
| 4 | xterm | `xterm` |

> **Note:** **Ptyxis** (`ptyxis`) and **GNOME Console** (`kgx`) are different terminals. `kgx` is not currently in the built-in list.

If none of these terminals is installed, Albert displays a message telling you which ones are supported.

## Requirements

- **Linux** with **Albert** supporting **Python Plugin Interface `4.0`** (`md_iid = "4.0"`).
  - *Note:* Albert Python Interface `5.0+` introduced breaking handler changes (`GeneratorQueryHandler`) and is not currently targeted.
- **Python 3.10+**
- **bash** and at least one supported terminal listed above.

## Development & Testing

The plugin has zero external runtime dependencies and keeps its logic separated from Albert so it can be tested anywhere:

- `core.py` — pure standard-library logic (alias parsing and validation, terminal/editor detection, query resolution, safe positional argument passing to `bash -c`, and process launching).
- `__init__.py` — thin Albert Interface `4.0` adapter (`configWidget` with HTML escaping, `handleTriggerQuery`, and timestamp-based alias reloading).

Run the same checks used in CI locally (no Albert installation required):

```bash
python -m pip install pytest ruff
ruff check .
ruff format --check .
pytest -v
```

GitHub Actions (`.github/workflows/ci.yml`) runs these checks on Python `3.10` and `3.12` on every push to `main` and pull request.

## Development Notes

This project was developed with an AI-assisted workflow. Requirements, code review, and runtime validation on Linux are owned by the author.

## License

Licensed under the [MIT License](LICENSE).
