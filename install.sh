#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/albert/python/plugins/shell_runner"
CONFIG_FILE="${XDG_CONFIG_HOME:-$HOME/.config}/albert/terminal-aliases.json"

if ! command -v python3 >/dev/null 2>&1; then
    echo "Error: python3 is required but not found on PATH." >&2
    exit 1
fi

if ! command -v albert >/dev/null 2>&1; then
    echo "Warning: 'albert' was not found on PATH. Continuing installation." >&2
fi

SUPPORTED_TERMINALS=("ptyxis" "gnome-terminal" "konsole" "xterm")
FOUND_TERMINAL=""
for term in "${SUPPORTED_TERMINALS[@]}"; do
    if command -v "$term" >/dev/null 2>&1; then
        FOUND_TERMINAL="$term"
        break
    fi
done

if [ -n "$FOUND_TERMINAL" ]; then
    echo "Detected terminal emulator: $FOUND_TERMINAL"
else
    echo "Warning: no supported terminal emulator found (${SUPPORTED_TERMINALS[*]})." >&2
fi

mkdir -p "$PLUGIN_DIR"
install -m 644 "$SCRIPT_DIR/__init__.py" "$PLUGIN_DIR/__init__.py"
install -m 644 "$SCRIPT_DIR/core.py" "$PLUGIN_DIR/core.py"
echo "Installed plugin files into: $PLUGIN_DIR"

if [ ! -f "$CONFIG_FILE" ]; then
    mkdir -p "$(dirname -- "$CONFIG_FILE")"
    cat > "$CONFIG_FILE" <<'EOF'
{
  "gs": "git status",
  "ll": "ls -lah --color=auto"
}
EOF
    echo "Created starter alias file: $CONFIG_FILE"
else
    echo "Keeping existing alias file: $CONFIG_FILE"
fi

cat <<'EOF'

Installation complete.

Next steps:
  1. Restart Albert safely:
       pkill -x albert 2>/dev/null || true; nohup albert >/dev/null 2>&1 &
  2. Open Albert Settings -> Plugins -> enable "Python plugins" (if needed) and toggle "Shell Runner" on.
  3. Test it with:
       cmd ls -la
       $ls -la
       cmd edit-aliases
EOF
