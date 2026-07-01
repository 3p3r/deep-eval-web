from __future__ import annotations

from typing import Any, Optional


class Context:
  def __init__(self, data: Optional[dict[str, Any]] = None):
    self._data = data or {}


_current = Context()


def attach(ctx: Context) -> object:
  global _current
  token = _current
  _current = ctx
  return token


def detach(token: object) -> None:
  global _current
  if isinstance(token, Context):
    _current = token


def get_current() -> Context:
  return _current
