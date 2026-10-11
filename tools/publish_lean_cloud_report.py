"""Publish bounded compiler feedback at one immutable, validated GitHub path.

This trusted publisher never imports or executes candidate code. Compilation
feedback does not constitute proof adoption.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

MAX_REPORT_BYTES = 256 * 1024
MAX_RESPONSE_BYTES = 2 * MAX_REPORT_BYTES + 64 * 1024
SHA_RE = re.compile(r"[0-9a-f]{40}")
REPOSITORY_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*")
STATUSES = {"passed", "failed", "setup_failed", "timeout"}
MODES = {"words", "smoke-pass", "smoke-fail"}


class PublishError(ValueError):
    """A report or publication failed validation."""


class ApiError(RuntimeError):
    """A GitHub operation failed without exposing credentials or response bodies."""

    def __init__(self, status: int) -> None:
        self.status = status
        super().__init__(f"GitHub API returned HTTP {status}")


def decimal_id(value: Any) -> str:
    """Validate an ID before using it in a path or trusted-context comparison."""
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise PublishError("Run IDs and attempts must be positive decimal IDs")
    result = str(value)
    if not re.fullmatch(r"[1-9][0-9]{0,19}", result):
        raise PublishError("Run IDs and attempts must be positive decimal IDs")
    return result


def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise PublishError("Duplicate JSON keys are prohibited")
        result[key] = value
    return result


def reject_constant(value: str) -> None:
    raise PublishError("Non-finite JSON numbers are prohibited")


def parse_report(raw: bytes) -> dict[str, Any]:
    """Read a bounded JSON object without duplicate keys or non-finite numbers."""
    if len(raw) > MAX_REPORT_BYTES:
        raise PublishError("Report exceeds the 256 KiB limit")
    try:
        report = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise PublishError("Report must be valid UTF-8 JSON") from exc
    if not isinstance(report, dict):
        raise PublishError("Report must be a JSON object")
    return report


def serialize_report(report: dict[str, Any]) -> bytes:
    try:
        text = json.dumps(report, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False)
        content = (text + "\n").encode("utf-8")
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise PublishError("Report cannot be serialized safely") from exc
    if len(content) > MAX_REPORT_BYTES:
        raise PublishError("Serialized report exceeds the 256 KiB limit")
    return content


def validate_snapshot_fields(report: dict[str, Any]) -> None:
    infrastructure = report.get("infrastructure_commit")
    if not isinstance(infrastructure, str) or not SHA_RE.fullmatch(infrastructure):
        raise PublishError("infrastructure_commit must be a full lowercase Git SHA")
    blob = report.get("source_blob")
    source_hash = report.get("source_sha256")
    if not isinstance(blob, str) or not SHA_RE.fullmatch(blob):
        raise PublishError("source_blob must be a full lowercase Git blob SHA")
    if not isinstance(source_hash, str) or not re.fullmatch(r"[0-9a-f]{64}", source_hash):
        raise PublishError("source_sha256 must be a full lowercase SHA256")


def validate_report(raw: bytes, *, run_id: str, attempt: str, workflow_commit: str, event: str) -> tuple[str, bytes]:
    """Return the fixed output path and deterministic, validated report bytes."""
    report = parse_report(raw)
    if type(report.get("schema_version")) is not int or report["schema_version"] != 1:
        raise PublishError("Unsupported report schema")
    if report.get("agent") != "LWORD1" or report.get("source_branch") != "lean01/lword1":
        raise PublishError("Report is outside the LWORD1 pilot")
    source = report.get("source_commit")
    if not isinstance(source, str) or not SHA_RE.fullmatch(source):
        raise PublishError("source_commit must be a full lowercase Git SHA")
    if not isinstance(workflow_commit, str) or not SHA_RE.fullmatch(workflow_commit):
        raise PublishError("Trusted workflow_commit must be a full lowercase Git SHA")
    if report.get("workflow_commit") != workflow_commit:
        raise PublishError("Report workflow_commit does not match the upstream workflow")
    validate_snapshot_fields(report)
    if event not in {"push", "workflow_dispatch"}:
        raise PublishError("Unsupported upstream workflow event")
    if event == "push" and (source != workflow_commit or report.get("mode") != "words"):
        raise PublishError("Push feedback must compile the workflow commit in words mode")
    report_run = decimal_id(report.get("run_id"))
    report_attempt = decimal_id(report.get("run_attempt"))
    if report_run != decimal_id(run_id) or report_attempt != decimal_id(attempt):
        raise PublishError("Report run identity does not match the trusted workflow context")
    if report.get("status") not in tuple(STATUSES) or report.get("mode") not in tuple(MODES):
        raise PublishError("Report has an unsupported terminal status or mode")
    content = serialize_report(report)
    return f"lean/check-results/LWORD1/{source}/{report_run}-{report_attempt}.json", content


class GitHubApi:
    """Minimal Contents API client with a fixed host and bounded responses."""

    def __init__(self, repository: str, token: str) -> None:
        if not REPOSITORY_RE.fullmatch(repository):
            raise PublishError("repository must be owner/name")
        if not token or "\n" in token or "\r" in token:
            raise PublishError("GH_TOKEN is missing or invalid")
        self.repository = repository
        self._token = token

    def request(
        self, method: str, path: str, body: dict[str, Any] | None = None, *, ref: str = "main"
    ) -> dict[str, Any]:
        url = f"https://api.github.com/repos/{self.repository}/contents/{path}"
        if method == "GET":
            if ref != "main" and not SHA_RE.fullmatch(ref):
                raise PublishError("GitHub read reference must be main or a full Git SHA")
            url += f"?ref={ref}"
        data = None if body is None else json.dumps(body).encode("utf-8")
        request = Request(
            url,
            data=data,
            method=method,
            headers={
                "Authorization": f"Bearer {self._token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "Content-Type": "application/json",
            },
        )
        try:
            with urlopen(request, timeout=30) as response:
                raw = response.read(MAX_RESPONSE_BYTES + 1)
        except HTTPError as exc:
            raise ApiError(exc.code) from None
        except (URLError, TimeoutError) as exc:
            raise PublishError("GitHub API connection failed") from exc
        if len(raw) > MAX_RESPONSE_BYTES:
            raise PublishError("GitHub API response exceeded the size limit")
        try:
            result = json.loads(raw)
        except (ValueError, UnicodeError) as exc:
            raise PublishError("GitHub API returned invalid JSON") from exc
        if not isinstance(result, dict):
            raise PublishError("GitHub API returned an unexpected response")
        return result


def existing_content(api: GitHubApi, path: str) -> bytes | None:
    try:
        result = api.request("GET", path)
    except ApiError as exc:
        if exc.status == 404:
            return None
        raise
    if result.get("type") != "file" or result.get("encoding") != "base64":
        raise PublishError("Existing report is not a base64-encoded file")
    encoded = result.get("content")
    if not isinstance(encoded, str) or len(encoded) > MAX_RESPONSE_BYTES:
        raise PublishError("Existing report has invalid content")
    try:
        decoded = base64.b64decode("".join(encoded.split()), validate=True)
    except ValueError as exc:
        raise PublishError("Existing report has invalid base64 content") from exc
    if len(decoded) > MAX_REPORT_BYTES:
        raise PublishError("Existing report exceeds the size limit")
    return decoded


def verify_source(api: GitHubApi, report: dict[str, Any]) -> None:
    """Authenticate the source snapshot using GitHub, without executing it."""
    result = api.request("GET", "lean/CollatzCandidates/Words.lean", ref=report["source_commit"])
    if result.get("type") != "file" or result.get("encoding") != "base64":
        raise PublishError("Source snapshot is not a base64-encoded file")
    encoded = result.get("content")
    if not isinstance(encoded, str) or len(encoded) > MAX_RESPONSE_BYTES:
        raise PublishError("Source snapshot exceeds the size limit")
    try:
        content = base64.b64decode("".join(encoded.split()), validate=True)
    except ValueError as exc:
        raise PublishError("Source snapshot has invalid base64 content") from exc
    if len(content) > MAX_REPORT_BYTES:
        raise PublishError("Source snapshot exceeds the size limit")
    blob = hashlib.sha1(f"blob {len(content)}\0".encode() + content).hexdigest()
    if blob != result.get("sha") or blob != report["source_blob"]:
        raise PublishError("Source Git blob does not match the compiler report")
    if hashlib.sha256(content).hexdigest() != report["source_sha256"]:
        raise PublishError("Source SHA256 does not match the compiler report")


def publish_report(api: GitHubApi, path: str, content: bytes) -> str:
    """Create only: reread on bounded conflicts, never send a SHA for overwrite."""
    if not re.fullmatch(r"lean/check-results/LWORD1/[0-9a-f]{40}/[1-9][0-9]{0,19}-[1-9][0-9]{0,19}\.json", path):
        raise PublishError("Publication path is outside the LWORD1 pilot")
    if len(content) > MAX_REPORT_BYTES:
        raise PublishError("Report exceeds the size limit")
    for _ in range(3):
        existing = existing_content(api, path)
        if existing is not None:
            if existing != content:
                raise PublishError("Immutable report already exists with different content")
            return f"https://github.com/{api.repository}/blob/main/{path}"
        try:
            api.request(
                "PUT",
                path,
                {
                    "message": "Record LWORD1 cloud compiler feedback",
                    "content": base64.b64encode(content).decode("ascii"),
                    "branch": "main",
                },
            )
            return f"https://github.com/{api.repository}/blob/main/{path}"
        except ApiError as exc:
            if exc.status not in {409, 422}:
                raise
    raise PublishError("GitHub content creation conflicts exceeded the retry limit")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--attempt", required=True)
    parser.add_argument("--workflow-commit", required=True)
    parser.add_argument("--event", choices=["push", "workflow_dispatch"], required=True)
    args = parser.parse_args(argv)
    try:
        with args.report.open("rb") as handle:
            raw = handle.read(MAX_REPORT_BYTES + 1)
        path, content = validate_report(
            raw,
            run_id=args.run_id,
            attempt=args.attempt,
            workflow_commit=args.workflow_commit,
            event=args.event,
        )
        api = GitHubApi(args.repository, os.environ.get("GH_TOKEN", ""))
        verify_source(api, parse_report(content))
        url = publish_report(api, path, content)
    except (PublishError, ApiError, OSError) as exc:
        # Filesystem and transport exceptions can include environment details.
        message = str(exc) if isinstance(exc, (PublishError, ApiError)) else "Cannot read report file"
        print(f"Publication failed: {message}", file=sys.stderr)
        return 1
    print(path)
    print(url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
