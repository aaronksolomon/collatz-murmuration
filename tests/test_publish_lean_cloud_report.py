"""Immutable cloud-feedback publication tests; all HTTP is mocked."""

import base64
import hashlib
import json
from typing import Any

import pytest

from tools.publish_lean_cloud_report import (
    MAX_REPORT_BYTES,
    ApiError,
    GitHubApi,
    PublishError,
    main,
    publish_report,
    validate_report,
    verify_source,
)


@pytest.fixture
def report() -> dict[str, Any]:
    return {
        "schema_version": 1,
        "agent": "LWORD1",
        "source_branch": "lean01/lword1",
        "source_commit": "a" * 40,
        "workflow_commit": "b" * 40,
        "infrastructure_commit": "c" * 40,
        "source_blob": hashlib.sha1(b"blob 5\0hello").hexdigest(),
        "source_sha256": hashlib.sha256(b"hello").hexdigest(),
        "run_id": "123",
        "run_attempt": "1",
        "status": "failed",
        "mode": "words",
        "commands": [{"stderr": "Lean diagnostic\n", "exit_code": 1}],
    }


def validated(report: dict[str, Any]) -> tuple[str, bytes]:
    return validate_report(
        json.dumps(report).encode(), run_id="123", attempt="1", workflow_commit="b" * 40, event="workflow_dispatch"
    )


class FakeApi(GitHubApi):
    def __init__(self, responses: list[dict[str, Any] | ApiError]) -> None:
        super().__init__("owner/repo", "mock-token")
        self.responses = responses
        self.calls: list[tuple[str, str, dict[str, Any] | None]] = []

    def request(
        self, method: str, path: str, body: dict[str, Any] | None = None, *, ref: str = "main"
    ) -> dict[str, Any]:
        self.calls.append((method, path, body))
        response = self.responses.pop(0)
        if isinstance(response, ApiError):
            raise response
        return response


def file_response(content: bytes) -> dict[str, Any]:
    return {"type": "file", "encoding": "base64", "content": base64.b64encode(content).decode()}


def test_creation_only_fixed_path(report):
    path, content = validated(report)
    api = FakeApi([ApiError(404), {"content": {}}])
    url = publish_report(api, path, content)
    assert path == f"lean/check-results/LWORD1/{'a' * 40}/123-1.json"
    assert url == f"https://github.com/owner/repo/blob/main/{path}"
    method, sent_path, body = api.calls[1]
    assert (method, sent_path) == ("PUT", path)
    assert body["branch"] == "main"
    assert "sha" not in body
    assert base64.b64decode(body["content"]) == content


def test_idempotence(report):
    path, content = validated(report)
    api = FakeApi([file_response(content)])
    publish_report(api, path, content)
    assert len(api.calls) == 1


def test_immutable_no_overwrite(report):
    path, content = validated(report)
    api = FakeApi([file_response(b"different")])
    with pytest.raises(PublishError, match="Immutable"):
        publish_report(api, path, content)
    assert [call[0] for call in api.calls] == ["GET"]


@pytest.mark.parametrize("status", [409, 422])
def test_conflict_rechecks_before_retry(report, status):
    path, content = validated(report)
    api = FakeApi([ApiError(404), ApiError(status), file_response(content)])
    publish_report(api, path, content)
    assert [call[0] for call in api.calls] == ["GET", "PUT", "GET"]


def test_conflicts_are_bounded(report):
    path, content = validated(report)
    api = FakeApi([ApiError(404), ApiError(409)] * 3)
    with pytest.raises(PublishError, match="retry limit"):
        publish_report(api, path, content)
    assert len(api.calls) == 6


def test_other_api_error_is_not_retried(report):
    path, content = validated(report)
    api = FakeApi([ApiError(403)])
    with pytest.raises(ApiError):
        publish_report(api, path, content)
    assert len(api.calls) == 1


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("schema_version", True),
        ("schema_version", 2),
        ("agent", "LCHECK1"),
        ("source_branch", "../main"),
        ("source_branch", "lean01/lcheck1"),
        ("source_commit", "../main"),
        ("source_commit", "a" * 39),
        ("source_commit", "A" * 40),
        ("workflow_commit", "x" * 40),
        ("run_id", "124"),
        ("run_id", "../123"),
        ("run_id", True),
        ("run_attempt", "2"),
        ("run_attempt", "01"),
        ("status", "setup_pending"),
        ("status", "success"),
        ("mode", "arbitrary"),
    ],
)
def test_rejects_invalid_report(report, key, value):
    report[key] = value
    with pytest.raises(PublishError):
        validated(report)


@pytest.mark.parametrize(
    "raw", [b"{}", b"[]", b"invalid", b"\xff", b'{"schema_version":1,"schema_version":1}', b'{"x":NaN}']
)
def test_malformed_json(raw):
    with pytest.raises(PublishError):
        validate_report(raw, run_id="123", attempt="1", workflow_commit="b" * 40, event="workflow_dispatch")


def test_report_limit(report):
    with pytest.raises(PublishError, match="limit"):
        validate_report(
            b" " * (MAX_REPORT_BYTES + 1),
            run_id="123",
            attempt="1",
            workflow_commit="b" * 40,
            event="workflow_dispatch",
        )
    report["diagnostic"] = "\x00" * 50000
    with pytest.raises(PublishError, match="limit"):
        validated(report)


def test_deterministic_json(report):
    _, first = validated(report)
    _, second = validated(dict(reversed(list(report.items()))))
    assert first == second


@pytest.mark.parametrize("repository", ["../repo", "owner/repo/extra", "owner/repo?ref=x", "owner", "owner/repo\n"])
def test_invalid_repository(repository):
    with pytest.raises(PublishError):
        GitHubApi(repository, "mock-token")


def test_path_traversal_rejected_without_http():
    api = FakeApi([])
    with pytest.raises(PublishError):
        publish_report(api, "lean/check-results/LWORD1/../../x", b"{}")
    assert api.calls == []


def test_cli_never_prints_token_or_diagnostics(tmp_path, monkeypatch, capsys, report):
    path = tmp_path / "report.json"
    path.write_text(json.dumps(report))
    monkeypatch.setenv("GH_TOKEN", "secret-token")
    monkeypatch.setattr(GitHubApi, "request", lambda *args, **kwargs: (_ for _ in ()).throw(ApiError(403)))
    assert (
        main(
            [
                "--report",
                str(path),
                "--repository",
                "owner/repo",
                "--run-id",
                "123",
                "--attempt",
                "1",
                "--workflow-commit",
                "b" * 40,
                "--event",
                "workflow_dispatch",
            ]
        )
        == 1
    )
    captured = capsys.readouterr()
    assert "secret-token" not in captured.err
    assert "Lean diagnostic" not in captured.err
    assert "HTTP 403" in captured.err


def test_reject_utf16(report):
    with pytest.raises(PublishError):
        validate_report(
            json.dumps(report).encode("utf-16"),
            run_id="123",
            attempt="1",
            workflow_commit="b" * 40,
            event="workflow_dispatch",
        )


@pytest.mark.parametrize("field", ["status", "mode"])
def test_non_scalar_status_mode_rejected(report, field):
    report[field] = []
    with pytest.raises(PublishError):
        validated(report)


def test_transport_fixed_api_and_main_reference(monkeypatch):
    from io import BytesIO

    requests = []

    def fake_open(request, timeout):
        requests.append((request, timeout))
        return BytesIO(b'{"type":"file"}')

    monkeypatch.setattr("tools.publish_lean_cloud_report.urlopen", fake_open)
    api = GitHubApi("owner/repo", "mock-token")
    path = f"lean/check-results/LWORD1/{'a' * 40}/123-1.json"
    api.request("GET", path)
    request, timeout = requests[0]
    assert request.full_url == f"https://api.github.com/repos/owner/repo/contents/{path}?ref=main"
    assert request.get_header("Authorization") == "Bearer mock-token"
    assert timeout == 30


def test_cli_success_outputs_only_path_and_url(tmp_path, monkeypatch, capsys, report):
    report_path = tmp_path / "report.json"
    report_path.write_text(json.dumps(report))
    monkeypatch.setenv("GH_TOKEN", "mock-token")
    source = file_response(b"hello")
    source["sha"] = report["source_blob"]
    replies = [source, ApiError(404), {}]

    def request(*args, **kwargs):
        result = replies.pop(0)
        if isinstance(result, ApiError):
            raise result
        return result

    monkeypatch.setattr(GitHubApi, "request", request)
    assert (
        main(
            [
                "--report",
                str(report_path),
                "--repository",
                "owner/repo",
                "--run-id",
                "123",
                "--attempt",
                "1",
                "--workflow-commit",
                "b" * 40,
                "--event",
                "workflow_dispatch",
            ]
        )
        == 0
    )
    captured = capsys.readouterr()
    path = f"lean/check-results/LWORD1/{'a' * 40}/123-1.json"
    assert captured.out == f"{path}\nhttps://github.com/owner/repo/blob/main/{path}\n"
    assert captured.err == ""


def test_workflow_commit_must_match_context(report):
    with pytest.raises(PublishError, match="upstream workflow"):
        validate_report(
            json.dumps(report).encode(), run_id="123", attempt="1", workflow_commit="d" * 40, event="workflow_dispatch"
        )


@pytest.mark.parametrize("mode", ["words", "smoke-pass", "smoke-fail"])
def test_push_restricts_source_and_mode(report, mode):
    report["mode"] = mode
    with pytest.raises(PublishError, match="Push feedback"):
        validate_report(json.dumps(report).encode(), run_id="123", attempt="1", workflow_commit="b" * 40, event="push")
    report["source_commit"] = "b" * 40
    if mode == "words":
        validate_report(json.dumps(report).encode(), run_id="123", attempt="1", workflow_commit="b" * 40, event="push")
    else:
        with pytest.raises(PublishError, match="Push feedback"):
            validate_report(
                json.dumps(report).encode(), run_id="123", attempt="1", workflow_commit="b" * 40, event="push"
            )


def test_authenticates_source_file(report):
    response = file_response(b"hello")
    response["sha"] = report["source_blob"]
    api = FakeApi([response])
    verify_source(api, report)
    assert api.calls[0][:2] == ("GET", "lean/CollatzCandidates/Words.lean")


@pytest.mark.parametrize("field", ["source_blob", "source_sha256"])
def test_source_hash_mismatch(report, field):
    response = file_response(b"hello")
    response["sha"] = report["source_blob"]
    report[field] = "0" * len(report[field])
    with pytest.raises(PublishError, match="does not match"):
        verify_source(FakeApi([response]), report)


def test_source_api_blob_mismatch(report):
    response = file_response(b"hello")
    response["sha"] = "0" * 40
    with pytest.raises(PublishError, match="Git blob"):
        verify_source(FakeApi([response]), report)


@pytest.mark.parametrize("field", ["source_blob", "source_sha256", "infrastructure_commit"])
def test_source_metadata_required(report, field):
    del report[field]
    with pytest.raises(PublishError):
        validated(report)
