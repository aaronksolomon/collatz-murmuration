"""Offline checks of the real TNH CLI through an in-memory HTTP transport."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx
import run_call


class RunnerTests(unittest.TestCase):
    def test_cli_success_and_failures_never_retry(self) -> None:
        folder = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory(prefix="cr08-offline-") as temporary:
            base = Path(temporary).resolve()
            (base / "input.md").write_text("OFFLINE TEST ONLY", encoding="utf-8")
            for case in ("success", "rate_limit", "connection_error", "empty", "budget"):
                with self.subTest(case=case):
                    self._check_case(folder, base, case)

    def _check_case(self, folder: Path, base: Path, case: str) -> None:
        captured = []

        def respond(request: httpx.Request) -> httpx.Response:
            captured.append(json.loads(request.content))
            if case == "connection_error":
                raise httpx.ConnectError("offline fixture", request=request)
            if case == "rate_limit":
                return httpx.Response(429, json={"error": {"message": "offline fixture"}})
            return httpx.Response(
                200,
                json={
                    "id": "offline-fixture",
                    "object": "chat.completion",
                    "created": 0,
                    "model": "gpt-5.6-sol",
                    "choices": [
                        {
                            "index": 0,
                            "message": {
                                "role": "assistant",
                                "content": "" if case == "empty" else "OFFLINE_OK",
                            },
                            "finish_reason": "stop",
                        }
                    ],
                    "usage": {"prompt_tokens": 20, "completion_tokens": 5, "total_tokens": 25},
                },
            )

        config = folder / "sol-config.json"
        if case == "budget":
            config = base / "budget.json"
            config.write_text(json.dumps({"max_dollars": 0.01}), encoding="utf-8")
        destination = base / "working_data" / "cr08" / case
        arguments = [
            "--call-id",
            case,
            "--config",
            str(config),
            "--prompt-dir",
            str(folder / "catalog"),
            "--prompt",
            "cr08_theory",
            "--input-file",
            str(base / "input.md"),
            "--model",
            "gpt-5.6-sol",
            "--call-dir",
            str(destination),
        ]
        with (
            patch.object(run_call, "_repository_root", return_value=base),
            patch.object(run_call, "_load_api_key", return_value="offline-not-a-key"),
            patch.object(run_call, "_http_transport", return_value=httpx.MockTransport(respond)),
        ):
            code = run_call.main(arguments)
        expected_requests = 0 if case == "budget" else 1
        self.assertEqual(len(captured), expected_requests)
        if captured:
            self.assertEqual(captured[0]["reasoning_effort"], "max")
            self.assertEqual(captured[0]["max_completion_tokens"], 128000)
            self.assertNotIn("temperature", captured[0])
        self.assertEqual(code == 0, case == "success")
        events = [json.loads(line) for line in (destination / "requests.jsonl").read_text().splitlines()]
        self.assertEqual(events[-1]["submitted_requests"], expected_requests)
        statuses = [json.loads(line) for line in (destination / "status.jsonl").read_text().splitlines()]
        self.assertEqual(statuses[-1]["event_type"], "terminal")
        for artifact in destination.iterdir():
            self.assertNotIn("offline-not-a-key", artifact.read_text())

    def test_transport_guard_blocks_second_submission(self) -> None:
        with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as stream:
            journal = run_call.Journal(stream, "guard", "gpt-5.6-sol")
            sent = []

            def respond(request: httpx.Request) -> httpx.Response:
                sent.append(request)
                return httpx.Response(200, json={})

            guard = run_call.SingleRequestTransport(httpx.MockTransport(respond), journal)
            request = httpx.Request(
                "POST",
                "https://api.openai.com/v1/chat/completions",
                json={"model": "gpt-5.6-sol", "reasoning_effort": "max", "max_completion_tokens": 128000},
            )
            guard.handle_request(request)
            with self.assertRaises(RuntimeError):
                guard.handle_request(request)
            self.assertEqual(len(sent), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
