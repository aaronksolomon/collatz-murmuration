"""Run one CR08 tnh-gen call with one durable, guarded HTTP submission.

Run with ../tnh-scholar/.venv/bin/python. This process-local shim leaves the
sibling checkout unchanged. It disables SDK, HTTP transport and TNH retries;
the independent transport counter rejects any further network request. A
request is conservatively charged immediately before transport, even when
connection failure leaves actual receipt/billing unknown. Only the coordinator
may allocate another invocation. No automatic follow-up is implemented.

TNH still owns prompt rendering, budget preflight, model-max resolution, output
provenance and its four-second status heartbeat. This wrapper adds an fsynced
request journal, a four-second heartbeat, exclusive fresh artifacts and a
3600-second read timeout. The timeout is per socket read, not a wall-clock SLA.
This run-local copy selects an explicit max or xhigh reasoning effort and binds
the transport guard and journal to that selected effort.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import signal
import sys
import threading
import time
from contextlib import ExitStack, redirect_stderr, redirect_stdout
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, TextIO
from unittest.mock import patch

import httpx
from dotenv import dotenv_values
from tenacity import Retrying, retry_never, stop_after_attempt


def _repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / ".git").exists():
            return parent
    raise RuntimeError("Cannot locate the Collatz repository")


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Journal:
    """Append and fsync accounting before a request can leave this process."""

    def __init__(
        self, stream: TextIO, call_id: str, model: str, reasoning_effort: str = "max"
    ) -> None:
        if reasoning_effort not in {"max", "xhigh"}:
            raise ValueError("CR08 reasoning effort must be max or xhigh")
        self.stream, self.call_id, self.model = stream, call_id, model
        self.reasoning_effort = reasoning_effort
        self.started = time.monotonic()
        self.attempts = 0
        self.lock = threading.RLock()

    def emit(self, event: str, **fields: Any) -> None:
        with self.lock:
            record = {
                "event": event,
                "timestamp": datetime.now(UTC).isoformat(),
                "elapsed_seconds": round(time.monotonic() - self.started, 3),
                "call_id": self.call_id,
                "model": self.model,
                "reasoning_effort": self.reasoning_effort,
                "submitted_requests": self.attempts,
                **fields,
            }
            self.stream.write(json.dumps(record, ensure_ascii=True) + "\n")
            self.stream.flush()
            os.fsync(self.stream.fileno())

    def reserve(self, request: httpx.Request) -> None:
        with self.lock:
            if self.attempts:
                self.emit("repeat_request_blocked")
                raise RuntimeError("CR08 permits only one HTTP request per invocation")
            expected = "https://api.openai.com/v1/chat/completions"
            if request.method != "POST" or str(request.url) != expected:
                self.emit("unexpected_request_blocked")
                raise RuntimeError("CR08 permits only the expected completion endpoint")
            body = json.loads(request.content)
            if body.get("model") != self.model or body.get("reasoning_effort") != self.reasoning_effort:
                raise RuntimeError("Model/effort differs from the authorized call")
            maximum = body.get("max_completion_tokens")
            if type(maximum) is not int or not 1 <= maximum <= 128000:
                raise RuntimeError("Missing or invalid model-max completion bound")
            if body.get("stream") or body.get("tools"):
                raise RuntimeError("CR08 runner supports text completion only")
            self.attempts = 1
            self.emit(
                "request_started",
                method=request.method,
                endpoint=expected,
                reasoning_effort=self.reasoning_effort,
                max_completion_tokens=maximum,
                request_body_sha256=hashlib.sha256(request.content).hexdigest(),
                request_body_bytes=len(request.content),
                accounting="reserved before transport; receipt/billing may be unknown",
            )


class SingleRequestTransport(httpx.BaseTransport):
    """Guard the actual transport boundary independently of retry settings."""

    def __init__(self, inner: httpx.BaseTransport, journal: Journal) -> None:
        self.inner, self.journal = inner, journal

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        self.journal.reserve(request)
        try:
            response = self.inner.handle_request(request)
            response.read()
        except BaseException as exc:
            self.journal.emit("request_failed", error_type=type(exc).__name__, billing_status="unknown")
            raise
        self._record_response(response)
        return response

    def _record_response(self, response: httpx.Response) -> None:
        try:
            body = response.json()
        except (ValueError, UnicodeDecodeError):
            body = {}
        if not isinstance(body, dict):
            body = {}
        choices = body.get("choices", [])
        self.journal.emit(
            "response_finished",
            http_status=response.status_code,
            provider_request_id=response.headers.get("x-request-id"),
            response_id=body.get("id"),
            resolved_model=body.get("model"),
            finish_reasons=[c.get("finish_reason") for c in choices if isinstance(c, dict)],
            usage=body.get("usage"),
            response_bytes=len(response.content),
        )

    def close(self) -> None:
        self.inner.close()


def _http_transport() -> httpx.BaseTransport:
    return httpx.HTTPTransport(retries=0)


def _load_api_key(path: Path) -> str:
    key = os.environ.get("OPENAI_API_KEY") or dotenv_values(path).get("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is unavailable from environment/credential file")
    return key


def _heartbeat(journal: Journal, stopped: threading.Event) -> None:
    while not stopped.wait(4.0):
        journal.emit("heartbeat")


def _cli_arguments(args: argparse.Namespace, call_dir: Path) -> list[str]:
    return [
        "--config",
        str(args.config),
        "--prompt-dir",
        str(args.prompt_dir),
        "--no-color",
        "run",
        "--prompt",
        args.prompt,
        "--input-file",
        str(args.input_file),
        "--model",
        args.model,
        "--reasoning",
        args.reasoning,
        "--no-max-tokens-limit",
        "--output-file",
        str(call_dir / "output.md"),
        "--status-file",
        str(call_dir / "status.jsonl"),
    ]


def _dispatch(args: argparse.Namespace, call_dir: Path, journal: Journal) -> int:
    from openai import OpenAI
    from tnh_scholar.cli_tools.tnh_gen import tnh_gen
    from tnh_scholar.gen_ai_service.providers import openai_client

    api_key = _load_api_key(args.credential_file)
    timeout = httpx.Timeout(3600.0, connect=10.0, write=60.0, pool=10.0)
    transport = SingleRequestTransport(_http_transport(), journal)
    with httpx.Client(transport=transport, timeout=timeout, follow_redirects=False) as client:

        def guarded_openai(*factory_args: Any, **kwargs: Any) -> OpenAI:
            kwargs.update(
                api_key=api_key,
                base_url="https://api.openai.com/v1/",
                max_retries=0,
                timeout=timeout,
                http_client=client,
            )
            return OpenAI(*factory_args, **kwargs)

        def no_retries(_self: Any) -> Retrying:
            return Retrying(stop=stop_after_attempt(1), retry=retry_never, reraise=True)

        with ExitStack() as stack:
            stack.enter_context(patch.dict(os.environ, {"OPENAI_API_KEY": api_key}))
            stack.enter_context(patch.object(tnh_gen, "load_dotenv", return_value=False))
            stack.enter_context(patch.object(openai_client, "OpenAI", guarded_openai))
            stack.enter_context(patch.object(openai_client.OpenAIClient, "_create_retry_caller", no_retries))
            stack.enter_context(patch.object(sys, "argv", ["tnh-gen", *_cli_arguments(args, call_dir)]))
            try:
                tnh_gen.main()
            except SystemExit as exc:
                return exc.code if isinstance(exc.code, int) else (0 if exc.code is None else 1)
    return 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--call-id", required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--prompt-dir", type=Path, required=True)
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--input-file", type=Path, required=True)
    parser.add_argument("--model", choices=("gpt-5.6-sol", "gpt-6-astra"), required=True)
    parser.add_argument("--reasoning", choices=("max", "xhigh"), default="max")
    parser.add_argument("--call-dir", type=Path, required=True)
    parser.add_argument("--credential-file", type=Path, default=Path("../tnh-scholar/.env"))
    return parser


def _interrupt(_signum: int, _frame: Any) -> None:
    raise KeyboardInterrupt


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", args.call_id):
        raise ValueError("call-id must be 1-64 alphanumeric/underscore/hyphen characters")
    call_dir = args.call_dir.resolve()
    call_dir.relative_to(_repository_root() / "working_data" / "cr08")
    for name in ("config", "prompt_dir", "input_file", "credential_file"):
        setattr(args, name, getattr(args, name).resolve())
    if not args.config.is_file() or not args.input_file.is_file() or not args.prompt_dir.is_dir():
        raise ValueError("Config, input file and prompt catalog must already exist")
    call_dir.mkdir(parents=True, exist_ok=False)
    code = 1
    with ExitStack() as stack:
        accounting = stack.enter_context((call_dir / "requests.jsonl").open("x", encoding="utf-8"))
        stdout = stack.enter_context((call_dir / "stdout.log").open("x", encoding="utf-8", buffering=1))
        stderr = stack.enter_context((call_dir / "stderr.log").open("x", encoding="utf-8", buffering=1))
        stack.enter_context(redirect_stdout(stdout))
        stack.enter_context(redirect_stderr(stderr))
        journal = Journal(accounting, args.call_id, args.model, args.reasoning)
        journal.emit(
            "invocation_started",
            pid=os.getpid(),
            input_sha256=_sha256(args.input_file),
            config_sha256=_sha256(args.config),
            runner_sha256=_sha256(Path(__file__)),
            python=sys.version.split()[0],
            sdk_retries=0,
            outer_attempts=1,
            transport_retries=0,
            timeout_seconds={"read": 3600, "connect": 10, "write": 60, "pool": 10},
        )
        stopped = threading.Event()
        heartbeat = threading.Thread(target=_heartbeat, args=(journal, stopped), daemon=True)
        heartbeat.start()
        previous_signal = signal.signal(signal.SIGTERM, _interrupt)
        try:
            code = _dispatch(args, call_dir, journal)
        except KeyboardInterrupt:
            code = 130
            journal.emit("invocation_interrupted", billing_status="unknown" if journal.attempts else "not_sent")
        except BaseException as exc:
            journal.emit("invocation_error", error_type=type(exc).__name__)
            print(f"Runner failed: {type(exc).__name__}", file=sys.stderr, flush=True)
        finally:
            signal.signal(signal.SIGTERM, previous_signal)
            stopped.set()
            heartbeat.join(timeout=5.0)
            journal.emit("invocation_finished", exit_code=code)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
