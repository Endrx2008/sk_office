# Copyright (C) 2026 Enrico Miot (EndrX)
# Licensed under GNU GPL v3 or later — see the LICENSE file or <https://www.gnu.org/licenses/>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Pick the model for a SKAI request, following SKAI Manager.

The model is chosen only in SKAI Manager (~/.config/skorpion-suite/settings.json):
skai_settings.pick_chat_model() returns the model chosen there when it is installed,
otherwise the installed chat model with the most parameters ("automatic"). Embedding
models are never picked. The settings file is read again on every request, so a change
in SKAI Manager counts at once. When SKAI Manager turned the AI off for the extension,
or there is no usable model, NoModelError is raised and the panels show the shared
"AI unavailable" message.
"""

from __future__ import annotations

from . import skai_settings
from .engine_client import DEFAULT_HOST, EngineError, list_models

NO_MODEL_MESSAGE = (
    "AI features are disabled.\n"
    "It looks like you turned off AI in the SKAI settings.\n"
    "Without a selected model, SKAI cannot function."
)


class NoModelError(EngineError):
    """No model can be used (AI turned off in SKAI Manager, the AI engine unreachable or
    without a chat model): the panels show NO_MODEL_MESSAGE (localized) as an alert
    instead of an error."""


_registered: set[str] = set()


def register_once(app_id: str, name: str, description: str) -> None:
    """List the extension in SKAI Manager (skai_settings.register_app), once per
    process. Never raises."""
    if app_id in _registered:
        return
    _registered.add(app_id)
    try:
        skai_settings.register_app(app_id, name, description, kinds=("chat",))
    except Exception:
        pass


def pick_best_model(host: str = DEFAULT_HOST, app_id: str = "") -> str:
    """Name of the model the extension `app_id` must use (see best_model)."""
    return best_model(host, app_id)[0]


def best_model(host: str = DEFAULT_HOST, app_id: str = "") -> tuple[str, float]:
    """(name, parameter count) of the model the extension `app_id` must use.

    AI turned off in SKAI Manager, the AI engine unreachable, no models, or only embedding
    models: NoModelError, so the panels show the same alert as every SKAI tool."""
    settings = skai_settings.read_settings()
    if not skai_settings.app_config(app_id, settings)["enabled"]:
        raise NoModelError(NO_MODEL_MESSAGE)
    try:
        models = list_models(host)
    except EngineError as exc:
        if "no models installed" in str(exc) or "could not reach the AI engine" in str(exc):
            raise NoModelError(NO_MODEL_MESSAGE) from exc
        raise
    # Only chat models are offered to the picker: an embedding model that was somehow
    # chosen as chat model is then ignored (automatic choice) instead of being used.
    models = skai_settings.chat_models(models)
    name = skai_settings.pick_chat_model(app_id, models, settings)
    if not name:
        raise NoModelError(NO_MODEL_MESSAGE)
    entry = next((m for m in models if str(m.get("name") or m.get("model") or "") == name), {})
    return name, skai_settings.parameter_count(entry)
