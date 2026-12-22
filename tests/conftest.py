"""Pytest configuration providing a minimal stub for the Albert host module.

Because Albert loads plugins directly from a root ``__init__.py``, pytest treats
the repository root as a Python package and imports ``__init__.py`` during test
setup. Registering a lightweight ``albert`` stub here lets the test suite run
without Albert installed.
"""

from __future__ import annotations

import sys
import types
from typing import Any


def _make_albert_stub() -> types.ModuleType:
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
    return albert_stub


sys.modules.setdefault("albert", _make_albert_stub())
