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
import time
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from tools.lean_cloud_registry import BRANCHES

MAX_REPORT_BYTES = 256 * 1024
MAX_RESPONSE_BYTES = 2 * MAX_REPORT_BYTES + 64 * 1024
SHA_RE = re.compile(r"[0-9a-f]{40}")
REPOSITORY_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*")
STATUSES = {"passed", "failed", "setup_failed", "timeout", "not_ready", "dependency_failed"}
MODES = {"words", "candidate", "smoke-pass", "smoke-fail"}
AGENTS = set(BRANCHES)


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


def validate_digest(value: Any, length: int, label: str) -> None:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{" + str(length) + "}", value):
        raise PublishError(f"{label} must be a full lowercase digest")


def validate_file_metadata(files: Any) -> None:
    if not isinstance(files, list):
        raise PublishError("Snapshot files must be a list")
    seen = set()
    for item in files:
        if not isinstance(item, dict) or set(item) != {"path", "blob", "sha256"}:
            raise PublishError("Snapshot file requires path, blob and sha256")
        path = item["path"]
        if not isinstance(path, str) or not re.fullmatch(
            r"(?:lean/[A-Za-z0-9_/]+\.lean|(?:tools|tests)/[A-Za-z0-9_]+\.py)", path
        ):
            raise PublishError("Unsafe snapshot path")
        if "//" in path or path in seen:
            raise PublishError("Duplicate or unsafe snapshot path")
        seen.add(path)
        validate_digest(item["blob"], 40, "File blob")
        validate_digest(item["sha256"], 64, "File SHA256")


def validate_team_snapshot(report: dict[str, Any]) -> None:
    validate_digest(report.get("infrastructure_commit"), 40, "infrastructure_commit")
    validate_digest(report.get("manifest_blob"), 40, "manifest_blob")
    validate_digest(report.get("manifest_sha256"), 64, "manifest_sha256")
    validate_file_metadata(report.get("source_files"))
    dependencies = report.get("dependencies")
    if not isinstance(dependencies, list):
        raise PublishError("Dependencies must be a list")
    providers = set()
    paths = {item["path"] for item in report["source_files"]}
    for dependency in dependencies:
        if not isinstance(dependency, dict) or set(dependency) != {"agent", "commit", "files"}:
            raise PublishError("Invalid dependency snapshot")
        provider = dependency["agent"]
        if (
            not isinstance(provider, str)
            or provider not in AGENTS
            or provider == report["agent"]
            or provider in providers
        ):
            raise PublishError("Invalid or duplicate dependency provider")
        providers.add(provider)
        validate_digest(dependency["commit"], 40, "Dependency commit")
        validate_file_metadata(dependency["files"])
        for item in dependency["files"]:
            if item["path"] in paths:
                raise PublishError("Duplicate provider file")
            paths.add(item["path"])
    targets = report.get("targets")
    if not isinstance(targets, list) or any(not isinstance(target, str) for target in targets):
        raise PublishError("Targets must be a list of strings")
    if report.get("status") == "passed" and (not targets or not report["source_files"]):
        raise PublishError("A passing report requires own files and targets")


def validate_report(
    raw: bytes, *, run_id: str, attempt: str, workflow_commit: str, event: str, source_branch: str | None = None
) -> tuple[str, bytes]:
    """Return the fixed output path and deterministic, validated report bytes."""
    report = parse_report(raw)
    version = report.get("schema_version")
    if type(version) is not int or version not in (1, 2):
        raise PublishError("Unsupported report schema")
    agent = report.get("agent")
    if not isinstance(agent, str) or agent not in AGENTS or report.get("source_branch") != BRANCHES[agent]:
        raise PublishError("Report is outside the registered Lean teams")
    if version == 1 and agent != "LWORD1":
        raise PublishError("Report is outside the LWORD1 pilot")
    source = report.get("source_commit")
    if not isinstance(source, str) or not SHA_RE.fullmatch(source):
        raise PublishError("source_commit must be a full lowercase Git SHA")
    if not isinstance(workflow_commit, str) or not SHA_RE.fullmatch(workflow_commit):
        raise PublishError("Trusted workflow_commit must be a full lowercase Git SHA")
    if report.get("workflow_commit") != workflow_commit:
        raise PublishError("Report workflow_commit does not match the upstream workflow")
    if version == 1:
        validate_snapshot_fields(report)
    else:
        validate_team_snapshot(report)
    validate_upstream_event(report, event, workflow_commit, source_branch)
    report_run = decimal_id(report.get("run_id"))
    report_attempt = decimal_id(report.get("run_attempt"))
    if report_run != decimal_id(run_id) or report_attempt != decimal_id(attempt):
        raise PublishError("Report run identity does not match the trusted workflow context")
    modes = {"words", "smoke-pass", "smoke-fail"} if version == 1 else {"candidate"}
    if report.get("status") not in tuple(STATUSES) or report.get("mode") not in tuple(modes):
        raise PublishError("Report has an unsupported terminal status or mode")
    content = serialize_report(report)
    return f"lean/check-results/{agent}/{source}/{report_run}-{report_attempt}.json", content


def validate_upstream_event(
    report: dict[str, Any], event: str, workflow_commit: str, source_branch: str | None
) -> None:
    source, version = report["source_commit"], report["schema_version"]
    if event not in {"push", "workflow_dispatch"}:
        raise PublishError("Unsupported upstream workflow event")
    if event == "push":
        if source != workflow_commit or report.get("mode") != ("words" if version == 1 else "candidate"):
            raise PublishError("Push feedback must compile the workflow commit in candidate mode")
        if (version == 2 or source_branch is not None) and source_branch != report["source_branch"]:
            raise PublishError("Report agent does not match trusted source branch")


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
    if report.get("schema_version") == 2:
        verify_team_source(api, report)
        return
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


def authenticated_file(api: GitHubApi, path: str, commit: str, blob: str, digest: str) -> bytes:
    result = api.request("GET", path, ref=commit)
    if result.get("type") != "file" or result.get("encoding") != "base64":
        raise PublishError("Snapshot is not an ordinary base64-encoded file")
    encoded = result.get("content")
    if not isinstance(encoded, str) or len(encoded) > MAX_RESPONSE_BYTES:
        raise PublishError("Snapshot exceeds the size limit")
    try:
        content = base64.b64decode("".join(encoded.split()), validate=True)
    except ValueError as exc:
        raise PublishError("Snapshot has invalid base64 content") from exc
    if len(content) > MAX_REPORT_BYTES:
        raise PublishError("Snapshot exceeds the size limit")
    actual_blob = hashlib.sha1(f"blob {len(content)}\0".encode() + content).hexdigest()
    if result.get("sha") != actual_blob or blob != actual_blob:
        raise PublishError("Snapshot Git blob does not match the compiler report")
    if hashlib.sha256(content).hexdigest() != digest:
        raise PublishError("Snapshot SHA256 does not match the compiler report")
    return content


def verify_team_source(api: GitHubApi, report: dict[str, Any]) -> None:
    # This module comes from the trusted infrastructure checkout, never candidate code.
    try:
        from tools.lean_cloud_check import NotReadyError, validate_plan
    except ModuleNotFoundError:
        from lean_cloud_check import NotReadyError, validate_plan

    raw = authenticated_file(
        api, "lean/cloud-check.json", report["source_commit"], report["manifest_blob"], report["manifest_sha256"]
    )
    plan = parse_report(raw)
    try:
        validate_plan(plan, report["agent"])
    except NotReadyError as exc:
        if report["status"] != "not_ready":
            raise PublishError("Incomplete manifest requires not_ready status") from exc
    except (TypeError, ValueError) as exc:
        raise PublishError("Invalid source manifest") from exc
    if "plan" in report and report["plan"] != plan:
        raise PublishError("Reported plan does not match authenticated manifest")
    if report["targets"] != plan["targets"] and not (
        report["status"] in {"not_ready", "setup_failed"} and report["targets"] == []
    ):
        raise PublishError("Reported targets do not match authenticated manifest")
    own_paths = {item["path"] for item in report["source_files"]}
    if not own_paths <= set(plan["files"]):
        raise PublishError("Source snapshot contains an unplanned file")
    if report["status"] == "passed" and own_paths != set(plan["files"]):
        raise PublishError("Passing report lacks planned owner files")
    for item in report["source_files"]:
        authenticated_file(api, item["path"], report["source_commit"], item["blob"], item["sha256"])
    verify_dependency_sources(api, report, plan)


def verify_dependency_sources(api: GitHubApi, report: dict[str, Any], plan: dict[str, Any]) -> None:
    planned = {item["agent"]: item for item in plan["dependencies"]}
    for dependency in report["dependencies"]:
        provider = dependency["agent"]
        expected = planned.get(provider)
        if expected is None or dependency["commit"] != expected["commit"]:
            raise PublishError("Dependency pin does not match authenticated manifest")
        paths = {item["path"] for item in dependency["files"]}
        if not paths <= set(expected["files"]) or (report["status"] == "passed" and paths != set(expected["files"])):
            raise PublishError("Dependency files do not match authenticated manifest")
        for item in dependency["files"]:
            authenticated_file(api, item["path"], dependency["commit"], item["blob"], item["sha256"])
    if report["status"] == "passed" and {item["agent"] for item in report["dependencies"]} != set(planned):
        raise PublishError("Passing report lacks planned dependencies")


def publish_report(api: GitHubApi, path: str, content: bytes) -> str:
    """Create only: reread on bounded conflicts, never send a SHA for overwrite."""
    if not re.fullmatch(
        r"lean/check-results/(?:"
        + "|".join(re.escape(agent) for agent in sorted(AGENTS))
        + r")/[0-9a-f]{40}/[1-9][0-9]{0,19}-[1-9][0-9]{0,19}\.json",
        path,
    ):
        raise PublishError("Publication path is outside the registered Lean teams")
    if len(content) > MAX_REPORT_BYTES:
        raise PublishError("Report exceeds the size limit")
    for retry in range(5):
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
                    "message": "Record Lean cloud compiler feedback",
                    "content": base64.b64encode(content).decode("ascii"),
                    "branch": "main",
                },
            )
            return f"https://github.com/{api.repository}/blob/main/{path}"
        except ApiError as exc:
            if exc.status not in {409, 422}:
                raise
            if retry < 4:
                time.sleep(0.25 * (2**retry))
    raise PublishError("GitHub content creation conflicts exceeded the retry limit")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--attempt", required=True)
    parser.add_argument("--workflow-commit", required=True)
    parser.add_argument("--source-branch")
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
            source_branch=args.source_branch,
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
