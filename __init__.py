"""Albert Shell Runner plugin.

Runs shell commands and custom JSON aliases in a terminal window from Albert.

Supported API: Albert Python Interface 5.0 (md_iid = "5.0").
"""

from __future__ import annotations

import contextlib
import html
import importlib.util
import logging
import sys
from collections.abc import Generator
from pathlib import Path
from types import ModuleType
from typing import Any

from albert import Action, GeneratorQueryHandler, PluginInstance, StandardItem


def _load_core() -> ModuleType:
    """Load the sibling ``core`` module in package, test, and standalone Albert contexts."""
    with contextlib.suppress(ImportError):
        from . import core as core_module

        return core_module

    core_path = Path(__file__).resolve().with_name("core.py")
    existing = sys.modules.get("core")
    if existing is not None:
        existing_file = getattr(existing, "__file__", None)
        if existing_file is not None and Path(existing_file).resolve() == core_path:
            return existing

    spec = importlib.util.spec_from_file_location(f"{__name__}.core", core_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load core module from {core_path}")
    core_module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = core_module
    spec.loader.exec_module(core_module)
    return core_module


core = _load_core()

logger = logging.getLogger(__name__)

md_iid = "5.0"
md_version = "1.2"
md_name = "Shell Runner"
md_description = "Run shell commands and custom aliases in a terminal from Albert"
md_license = "MIT"
md_url = "https://github.com/SCuteOff/albert-shell-runner"
md_authors = ["@SCuteOff"]


class DollarTriggerHandler(GeneratorQueryHandler):
    """Optional secondary trigger handler allowing ``$`` alongside ``cmd ``."""

    def __init__(self, plugin: Plugin) -> None:
        GeneratorQueryHandler.__init__(self)
        self._plugin = plugin

    def id(self) -> str:
        return f"{self._plugin.id()}_dollar"

    def name(self) -> str:
        return f"{md_name} ($)"

    def description(self) -> str:
        return "Run shell commands and custom aliases using the '$' trigger"

    def defaultTrigger(self) -> str:
        return "$"

    def synopsis(self, query: str = "") -> str:
        return self._plugin.synopsis(query)

    def items(self, context: Any) -> Generator[list[Any], None, None]:
        if not self._plugin.enable_dollar_trigger:
            return
        yield from self._plugin.items(context)


class Plugin(PluginInstance, GeneratorQueryHandler):
    """Albert trigger plugin that executes shell commands and aliases."""

    def __init__(self) -> None:
        PluginInstance.__init__(self)
        GeneratorQueryHandler.__init__(self)
        self.terminal: core.TerminalSpec | None = core.detect_terminal()
        self.config_path: Path = core.get_default_config_path()
        self._aliases_mtime_ns: int | None = None
        self.aliases: dict[str, str] = {}
        self._refresh_aliases(force=True)

        saved_dollar = self.readConfig("enable_dollar_trigger", bool)
        self._enable_dollar_trigger: bool = True if saved_dollar is None else bool(saved_dollar)
        self._dollar_handler = DollarTriggerHandler(self)

    @property
    def enable_dollar_trigger(self) -> bool:
        return self._enable_dollar_trigger

    @enable_dollar_trigger.setter
    def enable_dollar_trigger(self, value: bool) -> None:
        self._enable_dollar_trigger = bool(value)
        self.writeConfig("enable_dollar_trigger", self._enable_dollar_trigger)

    def extensions(self) -> list[Any]:
        """Expose the primary handler and, when enabled, the optional ``$`` handler."""
        if self._enable_dollar_trigger:
            return [self, self._dollar_handler]
        return [self]

    def _refresh_aliases(self, *, force: bool = False) -> None:
        """Reload aliases when the configuration file has been created, updated, or removed."""
        try:
            current_mtime_ns: int | None = self.config_path.stat().st_mtime_ns
        except OSError:
            current_mtime_ns = None

        if not force and current_mtime_ns == self._aliases_mtime_ns:
            return

        self._aliases_mtime_ns = current_mtime_ns
        self.aliases = core.load_aliases(self.config_path)

    def id(self) -> str:
        return __name__

    def name(self) -> str:
        return md_name

    def description(self) -> str:
        return md_description

    def defaultTrigger(self) -> str:
        return "cmd "

    def synopsis(self, query: str = "") -> str:
        return "<command or alias>"

    def configWidget(self) -> list[dict[str, Any]]:
        """Build the configuration widget for Albert settings."""
        self._refresh_aliases()

        alias_rows = [
            f"<b>{html.escape(alias)}</b> &rarr; <code>{html.escape(command)}</code>"
            for alias, command in sorted(self.aliases.items())
            if alias != core.EDIT_ALIASES_COMMAND
        ]
        alias_html = (
            "<br>".join(alias_rows) if alias_rows else "<i>No custom aliases configured.</i>"
        )
        terminal_label = (
            html.escape(self.terminal.name) if self.terminal is not None else "<i>None detected</i>"
        )
        escaped_path = html.escape(str(self.config_path))

        return [
            {
                "type": "checkbox",
                "property": "enable_dollar_trigger",
                "label": "Enable '$' trigger (in addition to 'cmd ')",
                "widget_properties": {
                    "toolTip": (
                        "Allow triggering commands with '$' (e.g. '$ls' or '$ ls'). "
                        "Restart Albert or reload the plugin after changing this setting."
                    )
                },
            },
            {
                "type": "label",
                "text": (
                    "<p><small><i>Note: Restart Albert (or disable and re-enable this plugin) "
                    "after toggling the <code>$</code> trigger so Albert updates its trigger "
                    "registration.</i></small></p>"
                ),
                "widget_properties": {"wordWrap": True},
            },
            {"type": "label", "text": "<h3>Configured Aliases</h3>"},
            {
                "type": "label",
                "text": (
                    '<div style="padding: 10px; border-left: 3px solid #4CAF50;">'
                    f"{alias_html}</div>"
                ),
                "widget_properties": {"wordWrap": True},
            },
            {"type": "label", "text": "<h3>Edit Aliases</h3>"},
            {
                "type": "label",
                "text": (
                    "<p>Run <code>cmd edit-aliases</code> (or <code>$edit-aliases</code>) in "
                    "Albert to open the JSON file using <code>$VISUAL</code>, "
                    "<code>$EDITOR</code>, or <code>nano</code>/<code>vi</code>. Changes reload "
                    "automatically.</p>"
                ),
                "widget_properties": {"wordWrap": True},
            },
            {
                "type": "label",
                "text": (
                    "<pre>{\n"
                    '  "update": "sudo apt update && sudo apt upgrade -y",\n'
                    '  "ll": "ls -lah --color=auto",\n'
                    '  "gs": "git status"\n'
                    "}</pre>"
                ),
            },
            {
                "type": "label",
                "text": (
                    f"<p><small>Config file: <code>{escaped_path}</code><br>"
                    f"Detected terminal: <code>{terminal_label}</code></small></p>"
                ),
                "widget_properties": {"wordWrap": True},
            },
        ]

    def items(self, context: Any) -> Generator[list[Any], None, None]:
        """Yield items for triggered queries (commands, aliases, and alias editing)."""
        self._refresh_aliases()

        if self.terminal is None:
            supported = ", ".join(spec.name for spec in core.SUPPORTED_TERMINALS)
            yield [
                StandardItem(
                    id="no_terminal",
                    text="No supported terminal emulator found",
                    subtext=f"Install one of: {supported}",
                )
            ]
            return

        resolved = core.resolve_query(context.query, self.aliases)

        if resolved.kind == "empty":
            user_aliases = sorted(
                name for name in self.aliases if name != core.EDIT_ALIASES_COMMAND
            )
            trigger = getattr(context, "trigger", "cmd ") or "cmd "
            subtext = (
                f"Aliases: {', '.join(user_aliases)} | Built-in: {core.EDIT_ALIASES_COMMAND}"
                if user_aliases
                else f"Run '{trigger}{core.EDIT_ALIASES_COMMAND}' to configure aliases"
            )
            yield [
                StandardItem(
                    id="help",
                    text="Type a shell command or alias",
                    subtext=subtext,
                )
            ]
            return

        if resolved.kind == "edit_aliases":
            editor_argv = core.resolve_editor()
            if editor_argv is None:
                yield [
                    StandardItem(
                        id="no_editor",
                        text="No text editor found",
                        subtext="Set $VISUAL or $EDITOR, or install nano or vi",
                    )
                ]
                return

            editor_display = " ".join(editor_argv)
            yield [
                StandardItem(
                    id="edit_aliases",
                    text=f"Edit aliases ({editor_display})",
                    subtext=f"Opens {self.config_path} in {self.terminal.name}",
                    actions=[
                        Action(
                            "edit",
                            "Edit aliases",
                            lambda term=self.terminal, ed=editor_argv: self._edit_aliases(term, ed),
                        )
                    ],
                )
            ]
            return

        command = resolved.command
        assert command is not None
        is_alias = resolved.kind == "alias"
        subtext = (
            f"Run in {self.terminal.name} (alias: {resolved.alias_name})"
            if is_alias
            else f"Run in {self.terminal.name}"
        )
        yield [
            StandardItem(
                id=f"run_{resolved.raw}",
                text=f"Run: {command}",
                subtext=subtext,
                actions=[
                    Action(
                        "run",
                        "Run in terminal",
                        lambda term=self.terminal, cmd=command: self._run_command(term, cmd),
                    )
                ],
            )
        ]

    def _run_command(self, terminal: core.TerminalSpec, command: str) -> None:
        """Launch a shell command inside the selected terminal."""
        argv = core.build_shell_terminal_argv(terminal, command)
        core.launch_process(argv)

    def _edit_aliases(self, terminal: core.TerminalSpec, editor_argv: list[str]) -> None:
        """Ensure the alias file exists and open it in the resolved editor."""
        try:
            core.ensure_config_file(self.config_path)
        except OSError as exc:
            logger.error("Failed to create alias config file %s: %s", self.config_path, exc)
            return
        argv = core.build_edit_terminal_argv(terminal, editor_argv, self.config_path)
        core.launch_process(argv)
