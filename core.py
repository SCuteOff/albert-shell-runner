"""Core, Albert-independent logic for the Albert Shell Runner plugin."""

from __future__ import annotations

import json
import logging
import os
import shlex
import shutil
import subprocess
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

logger = logging.getLogger(__name__)

EDIT_ALIASES_COMMAND = "edit-aliases"
DEFAULT_EDITORS: tuple[str, ...] = ("nano", "vi")
SHELL_WRAPPER_SCRIPT = 'bash -c "$1"; printf "\\n"; read -r -p "Press Enter to close..."'


@dataclass(frozen=True)
class TerminalSpec:
    """Supported terminal emulator binary and execution separator flag."""

    name: str
    exec_flag: str


SUPPORTED_TERMINALS: tuple[TerminalSpec, ...] = (
    TerminalSpec("ptyxis", "--"),
    TerminalSpec("gnome-terminal", "--"),
    TerminalSpec("konsole", "-e"),
    TerminalSpec("xterm", "-e"),
)

QueryKind = Literal["empty", "edit_aliases", "alias", "command"]


@dataclass(frozen=True)
class ResolvedQuery:
    """Structured result of resolving a user query against configured aliases."""

    kind: QueryKind
    raw: str
    command: str | None = None
    alias_name: str | None = None


def get_default_config_path(environ: Mapping[str, str] | None = None) -> Path:
    """Return the default path to the JSON alias configuration file."""
    env = os.environ if environ is None else environ
    xdg_config = env.get("XDG_CONFIG_HOME", "").strip()
    base = Path(xdg_config).expanduser() if xdg_config else Path.home() / ".config"
    return base / "albert" / "terminal-aliases.json"


def load_aliases(config_path: Path) -> dict[str, str]:
    """Load and validate command aliases from a JSON file.

    Returns an empty dictionary when the file is missing, unreadable, contains
    invalid JSON, or does not have a JSON object as its root value. Individual
    entries whose key or value is not a non-empty string are skipped.
    """
    if not config_path.exists():
        return {}

    try:
        raw_content = config_path.read_text(encoding="utf-8")
        data = json.loads(raw_content)
    except (OSError, json.JSONDecodeError) as exc:
        logger.warning("Failed to load aliases from %s: %s", config_path, exc)
        return {}

    if not isinstance(data, dict):
        logger.warning(
            "Invalid aliases file %s: expected a JSON object, got %s",
            config_path,
            type(data).__name__,
        )
        return {}

    aliases: dict[str, str] = {}
    for key, value in data.items():
        if not isinstance(key, str) or not isinstance(value, str):
            logger.warning("Skipping non-string alias entry in %s: %r", config_path, key)
            continue
        clean_key = key.strip()
        clean_value = value.strip()
        if not clean_key or not clean_value:
            logger.warning("Skipping empty alias entry in %s: %r", config_path, key)
            continue
        aliases[clean_key] = clean_value

    return aliases


def ensure_config_file(config_path: Path) -> None:
    """Create the alias configuration file with an empty JSON object if missing."""
    config_path.parent.mkdir(parents=True, exist_ok=True)
    if not config_path.exists():
        config_path.write_text("{}\n", encoding="utf-8")


def detect_terminal(
    terminals: Sequence[TerminalSpec] = SUPPORTED_TERMINALS,
    which: Callable[[str], str | None] = shutil.which,
) -> TerminalSpec | None:
    """Return the highest-priority terminal available on PATH, or None."""
    for terminal in terminals:
        if which(terminal.name) is not None:
            return terminal
    return None


def resolve_editor(
    environ: Mapping[str, str] | None = None,
    which: Callable[[str], str | None] = shutil.which,
) -> list[str] | None:
    """Resolve an editor command from $VISUAL, $EDITOR, or default fallbacks."""
    env = os.environ if environ is None else environ

    for var_name in ("VISUAL", "EDITOR"):
        raw = env.get(var_name, "").strip()
        if not raw:
            continue
        try:
            parts = shlex.split(raw)
        except ValueError as exc:
            logger.warning("Ignoring malformed %s value %r: %s", var_name, raw, exc)
            continue
        if parts and which(parts[0]) is not None:
            return parts

    for editor in DEFAULT_EDITORS:
        if which(editor) is not None:
            return [editor]

    return None


def resolve_query(raw_query: str, aliases: Mapping[str, str]) -> ResolvedQuery:
    """Classify and resolve a raw Albert query string."""
    stripped = raw_query.strip()
    if not stripped:
        return ResolvedQuery(kind="empty", raw=stripped)
    if stripped == EDIT_ALIASES_COMMAND:
        return ResolvedQuery(kind="edit_aliases", raw=stripped)
    if stripped in aliases:
        return ResolvedQuery(
            kind="alias",
            raw=stripped,
            command=aliases[stripped],
            alias_name=stripped,
        )
    return ResolvedQuery(kind="command", raw=stripped, command=stripped)


def build_shell_terminal_argv(terminal: TerminalSpec, command: str) -> list[str]:
    """Build argument vector to run a shell command in a terminal window.

    Passes the user command as positional parameter ``$1`` so it is never
    interpolated directly into the wrapper shell script.
    """
    return [
        terminal.name,
        terminal.exec_flag,
        "bash",
        "-c",
        SHELL_WRAPPER_SCRIPT,
        "_",
        command,
    ]


def build_edit_terminal_argv(
    terminal: TerminalSpec,
    editor_argv: Sequence[str],
    config_path: Path,
) -> list[str]:
    """Build argument vector to open the alias file directly in an editor."""
    return [terminal.name, terminal.exec_flag, *editor_argv, str(config_path)]


def launch_process(
    argv: Sequence[str],
    cwd: Path | None = None,
    popen: Callable[..., object] = subprocess.Popen,
) -> bool:
    """Spawn a detached terminal process without raising on OS launch errors."""
    target_cwd = Path.home() if cwd is None else cwd
    try:
        popen(
            list(argv),
            cwd=str(target_cwd),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError as exc:
        logger.error("Failed to launch %r: %s", list(argv), exc)
        return False
    return True
