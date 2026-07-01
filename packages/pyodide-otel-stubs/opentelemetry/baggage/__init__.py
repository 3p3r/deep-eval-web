from __future__ import annotations

from typing import Any, Optional

from opentelemetry.context import Context, get_current

_BAGGAGE_KEY = "_pyodide_otel_baggage"


def set_baggage(key: str, value: Any, context: Optional[Context] = None) -> Context:
  ctx = context or get_current()
  baggage = dict(getattr(ctx, "_data", {}).get(_BAGGAGE_KEY, {}))
  baggage[key] = value
  data = dict(getattr(ctx, "_data", {}))
  data[_BAGGAGE_KEY] = baggage
  return Context(data)


def get_baggage(key: str, context: Optional[Context] = None) -> Any:
  ctx = context or get_current()
  baggage = getattr(ctx, "_data", {}).get(_BAGGAGE_KEY, {})
  return baggage.get(key)
