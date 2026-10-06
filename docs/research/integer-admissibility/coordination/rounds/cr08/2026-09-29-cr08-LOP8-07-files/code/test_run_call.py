"""Offline tests of the run-local effort selection and one-request guard."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx
import run_call


class RunnerTests(unittest.TestCase):
    def test_cli_efforts_and_failures_never_retry(self) -> None:
        existing = Path(__file__).resolve().parents[2] / "2026-09-29-cr08-LOP8-01-files"
        with tempfile.TemporaryDirectory(prefix="cr08-effort-offline-") as temporary:
            base = Path(temporary).resolve()
            (base / "input.md").write_text("OFFLINE TEST ONLY", encoding="utf-8")
            for effort in ("max", "xhigh"):
                for case in ("success", "rate_limit", "connection_error", "empty", "budget"):
                    with self.subTest(effort=effort, case=case):
                        self._check_case(existing, base, case, effort)

    def _check_case(self, existing: Path, base: Path, case: str, effort: str) -> None:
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

        config = existing / "sol-config.json"
        if case == "budget":
            config = base / f"budget-{effort}.json"
            config.write_text(json.dumps({"max_dollars": 0.01}), encoding="utf-8")
        destination = base / "working_data" / "cr08" / f"{case}-{effort}"
        arguments = [
            "--call-id",
            f"{case}-{effort}",
            "--config",
            str(config),
            "--prompt-dir",
            str(existing / "catalog"),
            "--prompt",
            "cr08_theory",
            "--input-file",
            str(base / "input.md"),
            "--model",
            "gpt-5.6-sol",
            "--reasoning",
            effort,
            "--call-dir",
            str(destination),
        ]
        parsed = run_call._parser().parse_args(arguments)
        cli = run_call._cli_arguments(parsed, destination)
        self.assertEqual(cli[cli.index("--reasoning") + 1], effort)
        self.assertIn("--no-max-tokens-limit", cli)
        self.assertNotIn("--max-tokens", cli)
        with (
            patch.object(run_call, "_repository_root", return_value=base),
            patch.object(run_call, "_load_api_key", return_value="offline-not-a-key"),
            patch.object(run_call, "_http_transport", return_value=httpx.MockTransport(respond)),
            patch("socket.socket.connect", side_effect=RuntimeError("Offline test forbids network")),
            patch("socket.socket.connect_ex", side_effect=RuntimeError("Offline test forbids network")),
        ):
            code = run_call.main(arguments)
        expected_requests = 0 if case == "budget" else 1
        self.assertEqual(len(captured), expected_requests)
        if captured:
            self.assertEqual(captured[0]["reasoning_effort"], effort)
            self.assertEqual(captured[0]["max_completion_tokens"], 128000)
            self.assertNotIn("temperature", captured[0])
        self.assertEqual(code == 0, case == "success")
        events = [json.loads(line) for line in (destination / "requests.jsonl").read_text().splitlines()]
        self.assertEqual(events[-1]["submitted_requests"], expected_requests)
        self.assertTrue(all(event["reasoning_effort"] == effort for event in events))
        statuses = [json.loads(line) for line in (destination / "status.jsonl").read_text().splitlines()]
        self.assertEqual(statuses[-1]["event_type"], "terminal")
        for artifact in destination.iterdir():
            self.assertNotIn("offline-not-a-key", artifact.read_text())

    def test_mismatched_request_is_rejected_before_transport(self) -> None:
        valid = {"model": "gpt-5.6-sol", "reasoning_effort": "xhigh", "max_completion_tokens": 128000}
        variants = [
            ({**valid, "reasoning_effort": "max"}, "https://api.openai.com/v1/chat/completions"),
            ({**valid, "model": "gpt-6-astra"}, "https://api.openai.com/v1/chat/completions"),
            ({**valid, "max_completion_tokens": 128001}, "https://api.openai.com/v1/chat/completions"),
            ({**valid, "tools": [{"type": "function"}]}, "https://api.openai.com/v1/chat/completions"),
            (valid, "https://example.invalid/v1/chat/completions"),
        ]
        for body, endpoint in variants:
            with self.subTest(body=body, endpoint=endpoint), tempfile.TemporaryFile(mode="w+") as stream:
                sent = []

                def respond(request: httpx.Request) -> httpx.Response:
                    sent.append(request)
                    return httpx.Response(200, json={})

                journal = run_call.Journal(stream, "guard", "gpt-5.6-sol", "xhigh")
                guard = run_call.SingleRequestTransport(httpx.MockTransport(respond), journal)
                with self.assertRaises(RuntimeError):
                    guard.handle_request(httpx.Request("POST", endpoint, json=body))
                self.assertEqual(sent, [])
                self.assertEqual(journal.attempts, 0)

    def test_transport_guard_blocks_second_submission(self) -> None:
        with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as stream:
            journal = run_call.Journal(stream, "guard", "gpt-5.6-sol", "xhigh")
            sent = []

            def respond(request: httpx.Request) -> httpx.Response:
                sent.append(request)
                return httpx.Response(200, json={})

            guard = run_call.SingleRequestTransport(httpx.MockTransport(respond), journal)
            request = httpx.Request(
                "POST",
                "https://api.openai.com/v1/chat/completions",
                json={"model": "gpt-5.6-sol", "reasoning_effort": "xhigh", "max_completion_tokens": 128000},
            )
            guard.handle_request(request)
            with self.assertRaises(RuntimeError):
                guard.handle_request(request)
            self.assertEqual(len(sent), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
