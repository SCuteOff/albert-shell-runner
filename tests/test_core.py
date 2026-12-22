"""Unit tests for core logic and Albert plugin adapter behavior."""

from __future__ import annotations

import importlib.util
import json
import os
import sys
import types
from pathlib import Path
from typing import Any

import pytest

import core


class _FakeWhich:
    """Minimal PATH lookup helper for deterministic tests."""

    def __init__(self, available: set[str]) -> None:
        self.available = available

    def __call__(self, name: str) -> str | None:
        return f"/usr/bin/{name}" if name in self.available else None


def _load_plugin_module(monkeypatch: pytest.MonkeyPatch) -> types.ModuleType:
    """Import __init__.py with a lightweight stub for the Albert host module."""
    albert_stub = types.ModuleType("albert")

    class PluginInstance:
        def __init__(self) -> None:
            self._config: dict[str, Any] = {}

        def readConfig(self, key: str, value_type: type[Any]) -> Any:
            return self._config.get(key)

        def writeConfig(self, key: str, value: Any) -> None:
            self._config[key] = value

    class GeneratorQueryHandler:
        def __init__(self) -> None:
            pass

    class Action:
        def __init__(self, action_id: str, text: str, callable_: Any) -> None:
            self.id = action_id
            self.text = text
            self.callable = callable_

    class StandardItem:
        def __init__(
            self,
            id: str = "",
            text: str = "",
            subtext: str = "",
            actions: list[Action] | None = None,
        ) -> None:
            self.id = id
            self.text = text
            self.subtext = subtext
            self.actions = actions or []

    albert_stub.PluginInstance = PluginInstance
    albert_stub.GeneratorQueryHandler = GeneratorQueryHandler
    albert_stub.Action = Action
    albert_stub.StandardItem = StandardItem

    monkeypatch.setitem(sys.modules, "albert", albert_stub)

    plugin_path = Path(__file__).resolve().parent.parent / "__init__.py"
    spec = importlib.util.spec_from_file_location("terminal_plugin_test", plugin_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class _FakeQueryContext:
    def __init__(self, query: str, trigger: str = "cmd ") -> None:
        self.query = query
        self.trigger = trigger


def _collect_items(handler: Any, query: str, trigger: str = "cmd ") -> list[Any]:
    return [item for batch in handler.items(_FakeQueryContext(query, trigger)) for item in batch]


# --- Alias loading and config file management ---


def test_get_default_config_path_respects_xdg_config_home(tmp_path: Path) -> None:
    custom = tmp_path / "custom-config"
    assert (
        core.get_default_config_path(environ={"XDG_CONFIG_HOME": str(custom)})
        == custom / "albert" / "terminal-aliases.json"
    )
    assert (
        core.get_default_config_path(environ={})
        == Path.home() / ".config" / "albert" / "terminal-aliases.json"
    )


def test_load_aliases_valid_and_strips_whitespace(tmp_path: Path) -> None:
    config = tmp_path / "terminal-aliases.json"
    config.write_text(
        json.dumps({"  gs  ": " git status ", "ll": "ls -lah --color=auto"}),
        encoding="utf-8",
    )
    assert core.load_aliases(config) == {
        "gs": "git status",
        "ll": "ls -lah --color=auto",
    }


def test_load_aliases_missing_file(tmp_path: Path) -> None:
    assert core.load_aliases(tmp_path / "missing.json") == {}


def test_load_aliases_invalid_json(tmp_path: Path) -> None:
    config = tmp_path / "broken.json"
    config.write_text("{invalid json", encoding="utf-8")
    assert core.load_aliases(config) == {}


@pytest.mark.parametrize("payload", ['["a", "b"]', '"string"', "123", "null"])
def test_load_aliases_non_object_root(tmp_path: Path, payload: str) -> None:
    config = tmp_path / "not-object.json"
    config.write_text(payload, encoding="utf-8")
    assert core.load_aliases(config) == {}


def test_load_aliases_skips_invalid_entries(tmp_path: Path) -> None:
    config = tmp_path / "mixed.json"
    config.write_text(
        json.dumps(
            {
                "ok": "echo hi",
                "num": 42,
                "list": ["ls"],
                "empty_val": "   ",
                "   ": "ls",
            }
        ),
        encoding="utf-8",
    )
    assert core.load_aliases(config) == {"ok": "echo hi"}


def test_ensure_config_file_creates_starter_and_preserves_existing(tmp_path: Path) -> None:
    config = tmp_path / "nested" / "albert" / "terminal-aliases.json"
    core.ensure_config_file(config)
    assert config.exists()
    assert json.loads(config.read_text(encoding="utf-8")) == {}

    config.write_text('{"gs": "git status"}\n', encoding="utf-8")
    core.ensure_config_file(config)
    assert json.loads(config.read_text(encoding="utf-8")) == {"gs": "git status"}


# --- Terminal detection ---


def test_detect_terminal_respects_priority() -> None:
    found = core.detect_terminal(which=_FakeWhich({"xterm", "konsole", "gnome-terminal"}))
    assert found == core.TerminalSpec("gnome-terminal", "--")

    top = core.detect_terminal(which=_FakeWhich({"xterm", "ptyxis"}))
    assert top == core.TerminalSpec("ptyxis", "--")


def test_detect_terminal_fallback_and_none() -> None:
    assert core.detect_terminal(which=_FakeWhich({"xterm"})) == core.TerminalSpec("xterm", "-e")
    assert core.detect_terminal(which=_FakeWhich(set())) is None


# --- Editor resolution ---


def test_resolve_editor_visual_precedence_and_args() -> None:
    env = {"VISUAL": "nvim -u NONE", "EDITOR": "vim"}
    result = core.resolve_editor(environ=env, which=_FakeWhich({"nvim", "vim", "nano"}))
    assert result == ["nvim", "-u", "NONE"]


def test_resolve_editor_falls_back_when_visual_missing_or_malformed() -> None:
    env = {"VISUAL": "missing-editor", "EDITOR": "vim"}
    assert core.resolve_editor(environ=env, which=_FakeWhich({"vim"})) == ["vim"]

    bad_env = {"VISUAL": "'unterminated", "EDITOR": "nano"}
    assert core.resolve_editor(environ=bad_env, which=_FakeWhich({"nano"})) == ["nano"]


def test_resolve_editor_default_fallbacks_and_none() -> None:
    assert core.resolve_editor(environ={}, which=_FakeWhich({"nano", "vi"})) == ["nano"]
    assert core.resolve_editor(environ={}, which=_FakeWhich({"vi"})) == ["vi"]
    assert core.resolve_editor(environ={}, which=_FakeWhich(set())) is None


# --- Query resolution ---


def test_resolve_query_variants() -> None:
    aliases = {"gs": "git status", "edit-aliases": "echo override"}

    assert core.resolve_query("   ", aliases).kind == "empty"
    assert core.resolve_query("edit-aliases", aliases).kind == "edit_aliases"

    alias_result = core.resolve_query(" gs ", aliases)
    assert alias_result == core.ResolvedQuery(
        kind="alias",
        raw="gs",
        command="git status",
        alias_name="gs",
    )

    cmd_result = core.resolve_query("ls -la", aliases)
    assert cmd_result == core.ResolvedQuery(
        kind="command",
        raw="ls -la",
        command="ls -la",
    )


# --- Command construction and process launch ---


@pytest.mark.parametrize(
    ("terminal", "expected_flag"),
    [
        (core.TerminalSpec("ptyxis", "--"), "--"),
        (core.TerminalSpec("gnome-terminal", "--"), "--"),
        (core.TerminalSpec("konsole", "-e"), "-e"),
        (core.TerminalSpec("xterm", "-e"), "-e"),
    ],
)
def test_build_shell_terminal_argv_passes_command_positionally(
    terminal: core.TerminalSpec, expected_flag: str
) -> None:
    dangerous_cmd = 'echo "a; b" # comment; exit 1'
    argv = core.build_shell_terminal_argv(terminal, dangerous_cmd)
    assert argv == [
        terminal.name,
        expected_flag,
        "bash",
        "-c",
        core.SHELL_WRAPPER_SCRIPT,
        "_",
        dangerous_cmd,
    ]
    assert dangerous_cmd not in core.SHELL_WRAPPER_SCRIPT


def test_build_edit_terminal_argv_no_shell_and_preserves_spaces() -> None:
    terminal = core.TerminalSpec("konsole", "-e")
    config_path = Path("/home/user/my config/terminal-aliases.json")
    argv = core.build_edit_terminal_argv(terminal, ["nvim", "-u", "NONE"], config_path)
    assert argv == ["konsole", "-e", "nvim", "-u", "NONE", str(config_path)]
    assert "bash" not in argv


def test_launch_process_success_and_oserror(tmp_path: Path) -> None:
    captured: dict[str, Any] = {}

    def fake_popen(argv: list[str], **kwargs: Any) -> object:
        captured["argv"] = argv
        captured["kwargs"] = kwargs
        return object()

    assert core.launch_process(["xterm", "-e", "echo"], cwd=tmp_path, popen=fake_popen) is True
    assert captured["argv"] == ["xterm", "-e", "echo"]
    assert captured["kwargs"]["cwd"] == str(tmp_path)

    def failing_popen(argv: list[str], **kwargs: Any) -> object:
        raise OSError("not found")

    assert core.launch_process(["missing"], cwd=tmp_path, popen=failing_popen) is False


# --- Albert plugin adapter tests ---


def test_plugin_metadata_and_html_escaping(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    plugin_mod = _load_plugin_module(monkeypatch)
    assert plugin_mod.md_iid == "5.0"
    assert isinstance(plugin_mod.md_authors, list)

    config = tmp_path / "terminal-aliases.json"
    config.write_text(
        json.dumps({"<tag>": "echo 1 & 2 > /dev/null"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(core, "get_default_config_path", lambda: config)
    monkeypatch.setattr(core, "detect_terminal", lambda: core.TerminalSpec("ptyxis", "--"))

    plugin = plugin_mod.Plugin()
    widget = plugin.configWidget()
    widget_text = "\n".join(item["text"] for item in widget if "text" in item)
    assert "&lt;tag&gt;" in widget_text
    assert "echo 1 &amp; 2 &gt; /dev/null" in widget_text
    assert "<tag>" not in widget_text
    assert any(
        item.get("type") == "checkbox" and item.get("property") == "enable_dollar_trigger"
        for item in widget
    )


def test_plugin_optional_dollar_trigger(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    plugin_mod = _load_plugin_module(monkeypatch)
    config = tmp_path / "terminal-aliases.json"
    config.write_text(json.dumps({"ll": "ls -lah"}), encoding="utf-8")
    monkeypatch.setattr(core, "get_default_config_path", lambda: config)
    monkeypatch.setattr(core, "detect_terminal", lambda: core.TerminalSpec("ptyxis", "--"))

    plugin = plugin_mod.Plugin()
    assert plugin.enable_dollar_trigger is True
    extensions = plugin.extensions()
    assert len(extensions) == 2

    dollar_handler = extensions[1]
    assert dollar_handler.defaultTrigger() == "$"
    assert _collect_items(dollar_handler, "ls -la", "$")[0].text == "Run: ls -la"
    assert _collect_items(dollar_handler, " ll", "$")[0].text == "Run: ls -lah"

    plugin.enable_dollar_trigger = False
    assert plugin.readConfig("enable_dollar_trigger", bool) is False
    assert plugin.extensions() == [plugin]
    assert _collect_items(dollar_handler, "ls -la", "$") == []


def test_plugin_loads_sibling_core_without_sys_path(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delitem(sys.modules, "core", raising=False)
    monkeypatch.delitem(sys.modules, "terminal_plugin_test.core", raising=False)
    repo_root = Path(__file__).resolve().parent.parent
    monkeypatch.setattr(sys, "path", [p for p in sys.path if Path(p).resolve() != repo_root])

    plugin_mod = _load_plugin_module(monkeypatch)
    assert plugin_mod.core.EDIT_ALIASES_COMMAND == "edit-aliases"


def test_plugin_handles_missing_terminal_and_editor(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    plugin_mod = _load_plugin_module(monkeypatch)
    config = tmp_path / "terminal-aliases.json"
    monkeypatch.setattr(core, "get_default_config_path", lambda: config)

    monkeypatch.setattr(core, "detect_terminal", lambda: None)
    plugin_no_term = plugin_mod.Plugin()
    term_items = _collect_items(plugin_no_term, "ls")
    assert len(term_items) == 1
    assert term_items[0].id == "no_terminal"

    monkeypatch.setattr(core, "detect_terminal", lambda: core.TerminalSpec("xterm", "-e"))
    monkeypatch.setattr(core, "resolve_editor", lambda: None)
    plugin_no_editor = plugin_mod.Plugin()
    editor_items = _collect_items(plugin_no_editor, "edit-aliases")
    assert len(editor_items) == 1
    assert editor_items[0].id == "no_editor"


def test_plugin_reloads_aliases_when_file_changes(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    plugin_mod = _load_plugin_module(monkeypatch)
    config = tmp_path / "terminal-aliases.json"
    config.write_text(json.dumps({"gs": "git status"}), encoding="utf-8")

    monkeypatch.setattr(core, "get_default_config_path", lambda: config)
    monkeypatch.setattr(core, "detect_terminal", lambda: core.TerminalSpec("ptyxis", "--"))

    plugin = plugin_mod.Plugin()
    items_before = _collect_items(plugin, "ll")
    assert items_before[0].text == "Run: ll"

    config.write_text(json.dumps({"ll": "ls -lah"}), encoding="utf-8")
    # Ensure mtime_ns differs even on fast filesystems with coarse timestamp resolution.
    new_stat = config.stat()
    os.utime(config, ns=(new_stat.st_atime_ns, new_stat.st_mtime_ns + 1_000_000))

    items_after = _collect_items(plugin, "ll")
    assert items_after[0].text == "Run: ls -lah"
    assert "alias: ll" in items_after[0].subtext
