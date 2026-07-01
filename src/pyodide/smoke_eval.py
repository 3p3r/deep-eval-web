"""End-to-end deepeval smoke test against a local OpenAI-compatible API."""

from __future__ import annotations

import json
import os
from typing import Any

import requests


def _base_url() -> str:
    return os.environ.get("OPENAI_BASE_URL", "http://deezr:4000/v1").rstrip("/")


def _api_key() -> str:
    return os.environ.get("OPENAI_API_KEY", "local")


def _resolve_model_name(base_url: str, api_key: str) -> str:
    explicit = os.environ.get("OPENAI_MODEL_NAME")
    if explicit:
        return explicit

    response = requests.get(
        f"{base_url}/models",
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()

    models = payload.get("data") or payload.get("models") or []
    if not models:
        raise RuntimeError(f"No models returned from {base_url}/models")

    first = models[0]
    if isinstance(first, dict):
        model_id = first.get("id") or first.get("name")
    else:
        model_id = str(first)

    if not model_id:
        raise RuntimeError("Could not determine model id from /models response")

    return model_id


def run_smoke_eval() -> dict[str, Any]:
    from deepeval import evaluate
    from deepeval.evaluate.configs import AsyncConfig, DisplayConfig
    from deepeval.metrics import GEval
    from deepeval.models import GPTModel
    from deepeval.test_case import LLMTestCase, SingleTurnParams

    base_url = _base_url()
    api_key = _api_key()
    model_name = _resolve_model_name(base_url, api_key)

    model = GPTModel(model=model_name, base_url=base_url, api_key=api_key)
    metric = GEval(
        name="Correctness",
        criteria=(
            "Determine if the 'actual output' is correct based on the "
            "'expected output'."
        ),
        evaluation_params=[
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT,
        ],
        threshold=0.5,
        model=model,
    )
    test_case = LLMTestCase(
        input="What if these shoes don't fit?",
        actual_output="You have 30 days to get a full refund at no extra cost.",
        expected_output="We offer a 30-day full refund at no extra costs.",
    )

    result = evaluate(
        [test_case],
        [metric],
        async_config=AsyncConfig(run_async=False),
        display_config=DisplayConfig(show_indicator=False),
    )

    test_result = result.test_results[0]
    metric_data = test_result.metrics_data[0]

    return {
        "model": model_name,
        "base_url": base_url,
        "metric_name": metric_data.name,
        "score": metric_data.score,
        "success": metric_data.success,
        "reason": metric_data.reason,
        "deepeval_version": __import__("deepeval").__version__,
    }


def main() -> str:
    summary = run_smoke_eval()
    return json.dumps(summary, indent=2)
