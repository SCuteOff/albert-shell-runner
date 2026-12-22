# Albert Shell Runner

[![CI](https://github.com/SCuteOff/albert-shell-runner/actions/workflows/ci.yml/badge.svg)](https://github.com/SCuteOff/albert-shell-runner/actions/workflows/ci.yml)
[![Albert Python API 5.0](https://img.shields.io/badge/Albert%20Python%20API-5.0-4CAF50.svg)](https://albertlauncher.github.io/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A lightweight Python plugin for the [Albert](https://albertlauncher.github.io/) launcher on Linux. Run any shell command or saved shortcut directly from Albert in your terminal window — no extra dependencies required.

## What It Does

- **Run commands instantly:** Open Albert and type `cmd ls -la` or `$ls -la` to run commands in your terminal.
- **Two triggers (`cmd ` and optional `$`):** Use `cmd ` by default, or the shorter `$` prefix (both `$ls -la` and `$ ls -la` work). You can turn `$` on or off anytime in the plugin settings.
- **Custom shortcuts (aliases):** Save long commands under short names in a simple JSON file.
- **Quick alias editing:** Type `cmd edit-aliases` (or `$edit-aliases`) to open your shortcuts file in your preferred editor (`$VISUAL`, `$EDITOR`, `nano`, or `vi`). Changes apply immediately on the next query.
- **Automatic terminal detection:** Automatically finds your installed terminal emulator and warns you clearly if none is supported.

## Requirements

- **Linux** with **Albert** (Python Plugin Interface **5.0** and **Python plugins** enabled)
- **Python 3.10+**
- **bash** and at least one [supported terminal](#supported-terminals)

## Installation

1. **Download the plugin and run the installer:**

   ```bash
   git clone https://github.com/SCuteOff/albert-shell-runner.git
   cd albert-shell-runner
   ./install.sh
   ```

   This copies the plugin into `~/.local/share/albert/python/plugins/shell_runner` and creates a starter alias file at `~/.config/albert/terminal-aliases.json` if you don't already have one (respecting `$XDG_DATA_HOME` and `$XDG_CONFIG_HOME`). You can safely re-run `./install.sh` to update without overwriting your aliases.

2. **Restart Albert:**

   ```bash
   pkill -x albert 2>/dev/null || true; nohup albert >/dev/null 2>&1 &
   ```

3. **Enable the plugin in Albert:**

   - Open **Albert Settings** (`Alt+,` or the gear icon).
   - Go to **Plugins** and make sure **Python plugins** is enabled.
   - Toggle **Shell Runner** on.

<details>
<summary>Manual installation</summary>

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/albert/python/plugins/shell_runner"
cp __init__.py core.py "${XDG_DATA_HOME:-$HOME/.local/share}/albert/python/plugins/shell_runner/"
```

</details>

<details>
<summary>Uninstall</summary>

Remove the installed plugin folder and restart Albert:

```bash
rm -rf "${XDG_DATA_HOME:-$HOME/.local/share}/albert/python/plugins/shell_runner"
```

Your personal aliases file (`~/.config/albert/terminal-aliases.json`) is kept intact; delete it manually if you no longer need it.

</details>

## Usage

Open Albert and type `cmd ` or `$` followed by a shell command, an alias, or `edit-aliases`:

```text
cmd ls -la
$ls -la
$ htop
cmd edit-aliases
$update
```

- Commands run in your home directory (`~`).
- When a command finishes, the terminal stays open (`Press Enter to close...`) so you can read the output.
- **Disabling or changing triggers:** Open **Albert Settings → Plugins → Shell Runner** to toggle **Enable '$' trigger**. After toggling it, restart Albert (or disable and re-enable the plugin) so Albert updates its trigger registration. You can also remap triggers in **Albert Settings → Query**.

## Custom Aliases

Aliases live in `~/.config/albert/terminal-aliases.json` as simple `"shortcut": "command"` pairs:

```json
{
  "update": "sudo apt update && sudo apt upgrade -y",
  "ll": "ls -lah --color=auto",
  "gs": "git status",
  "ports": "ss -tulpn"
}
```

- Run `cmd edit-aliases` (or `$edit-aliases`) to open this file directly in your editor.
- Save the file and your changes take effect on the very next query — no need to restart Albert.
- If the file is missing or contains invalid JSON, the plugin skips it safely instead of crashing.

## Supported Terminals

The plugin automatically uses the first available terminal in this order:

| Priority | Terminal | Command |
| :--- | :--- | :--- |
| 1 | Ptyxis | `ptyxis` |
| 2 | GNOME Terminal | `gnome-terminal` |
| 3 | Konsole | `konsole` |
| 4 | xterm | `xterm` |

> **Note:** **Ptyxis** (`ptyxis`) and **GNOME Console** (`kgx`) are different terminals; `kgx` is not currently in the built-in list.

## Troubleshooting

- **The plugin doesn't appear in Albert:** Make sure **Python plugins** is enabled in Albert Settings, restart Albert, and verify your Albert version supports Python Plugin Interface `5.0`.
- **The `$` trigger still fires after unchecking it:** Restart Albert (or uncheck and re-check **Shell Runner** in Plugins) so Albert unregisters the `$` trigger.
- **"No supported terminal emulator found":** Install one of the terminals listed in [Supported Terminals](#supported-terminals).

## Contributing

Bug reports, ideas, and pull requests are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup, architecture notes, and test/lint instructions.

## Development Notes

This project was developed with an AI-assisted workflow. Requirements, code review, and runtime validation on Linux are owned by the author.

## License

Licensed under the [MIT License](LICENSE).
