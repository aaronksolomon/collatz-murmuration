"""Immutable cloud-feedback publication tests; all HTTP is mocked."""

import base64
import hashlib
import json
from typing import Any

import pytest

from tools.lean_cloud_registry import BRANCHES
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


@pytest.fixture(autouse=True)
def no_retry_sleep(monkeypatch):
    monkeypatch.setattr("tools.publish_lean_cloud_report.time.sleep", lambda delay: None)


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
    api = FakeApi([ApiError(404), ApiError(409)] * 5)
    with pytest.raises(PublishError, match="retry limit"):
        publish_report(api, path, content)
    assert len(api.calls) == 10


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


def schema2_report(agent="LWORD1", status="passed"):
    from tools.lean_cloud_check import OWNERS, REQUIRED_PEERS, module_name

    files = [path for path in OWNERS[agent] if path.endswith(".lean")]
    dependencies = [
        {"agent": peer, "commit": "d" * 40, "files": [path for path in OWNERS[peer] if path.endswith(".lean")]}
        for peer in REQUIRED_PEERS[agent]
    ]
    plan = {
        "schema_version": 1,
        "agent": agent,
        "files": files,
        "targets": [module_name(path) for path in files],
        "dependencies": dependencies,
    }
    manifest = json.dumps(plan).encode()

    def receipt(path):
        return {
            "path": path,
            "blob": hashlib.sha1(b"blob 5\0hello").hexdigest(),
            "sha256": hashlib.sha256(b"hello").hexdigest(),
        }

    report = {
        "schema_version": 2,
        "agent": agent,
        "source_branch": BRANCHES[agent],
        "source_commit": "a" * 40,
        "workflow_commit": "b" * 40,
        "infrastructure_commit": "c" * 40,
        "manifest_blob": hashlib.sha1(f"blob {len(manifest)}\0".encode() + manifest).hexdigest(),
        "manifest_sha256": hashlib.sha256(manifest).hexdigest(),
        "run_id": "123",
        "run_attempt": "1",
        "mode": "candidate",
        "status": status,
        "targets": plan["targets"],
        "plan": plan,
        "source_files": [receipt(path) for path in files],
        "dependencies": [
            {**dependency, "files": [receipt(path) for path in dependency["files"]]} for dependency in dependencies
        ],
    }
    return report, manifest


def snapshot_response(raw):
    response = file_response(raw)
    response["sha"] = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    return response


def snapshot_api(report, manifest):
    count = len(report["source_files"]) + sum(len(dependency["files"]) for dependency in report["dependencies"])
    return FakeApi([snapshot_response(manifest)] + [snapshot_response(b"hello") for _ in range(count)])


@pytest.mark.parametrize("agent", list(BRANCHES))
def test_team_agents_publish_authenticated_owned_snapshots(agent):
    report, manifest = schema2_report(agent)
    path, content = validated(report)
    assert path.startswith(f"lean/check-results/{agent}/")
    verify_source(snapshot_api(report, manifest), json.loads(content))
    api = FakeApi([ApiError(404), {}])
    publish_report(api, path, content)
    assert api.calls[-1][0] == "PUT"


@pytest.mark.parametrize("agent", [agent for agent in BRANCHES if agent != "LWORD1"])
def test_push_binds_team_identity_to_trusted_branch(agent):
    report, _ = schema2_report(agent)
    report["source_commit"] = "b" * 40
    kwargs = {"run_id": "123", "attempt": "1", "workflow_commit": "b" * 40, "event": "push"}
    with pytest.raises(PublishError, match="trusted source branch"):
        validate_report(json.dumps(report).encode(), **kwargs)
    with pytest.raises(PublishError, match="trusted source branch"):
        validate_report(json.dumps(report).encode(), source_branch="lean01/lword1", **kwargs)
    validate_report(json.dumps(report).encode(), source_branch=BRANCHES[agent], **kwargs)


@pytest.mark.parametrize("field", ["manifest_blob", "manifest_sha256"])
def test_manifest_hash_authenticated(field):
    report, manifest = schema2_report()
    report[field] = "0" * len(report[field])
    with pytest.raises(PublishError, match="does not match"):
        verify_source(snapshot_api(report, manifest), report)


def test_dependency_pin_must_match_manifest():
    report, manifest = schema2_report("LREUSE1")
    report["dependencies"][0]["commit"] = "e" * 40
    with pytest.raises(PublishError, match="Dependency pin"):
        verify_source(snapshot_api(report, manifest), report)


@pytest.mark.parametrize("field", ["blob", "sha256"])
def test_dependency_hash_authenticated(field):
    report, manifest = schema2_report("LREUSE1")
    report["dependencies"][0]["files"][0][field] = "0" * len(report["dependencies"][0]["files"][0][field])
    with pytest.raises(PublishError, match="does not match"):
        verify_source(snapshot_api(report, manifest), report)


def test_snapshot_unknown_module_rejected():
    report, manifest = schema2_report()
    report["source_files"][0]["path"] = "lean/CollatzCandidates/Unknown.lean"
    with pytest.raises(PublishError, match="unplanned"):
        verify_source(snapshot_api(report, manifest), report)


@pytest.mark.parametrize("path", ["../Words.lean", "lean/../Words.lean", "lean/lakefile.toml", "lean//Words.lean"])
def test_team_snapshot_unsafe_path_rejected(path):
    report, _ = schema2_report()
    report["source_files"][0]["path"] = path
    with pytest.raises(PublishError):
        validated(report)


def test_duplicate_provider_file_rejected():
    report, _ = schema2_report("LREUSE1")
    report["dependencies"][0]["files"] = report["source_files"]
    with pytest.raises(PublishError, match="Duplicate provider file"):
        validated(report)


@pytest.mark.parametrize("status", ["not_ready", "dependency_failed", "setup_failed", "timeout"])
def test_terminal_failure_can_publish_partial_snapshots(status):
    report, manifest = schema2_report("LCYCLE1", status)
    report["source_files"] = []
    report["dependencies"] = []
    validated(report)
    api = snapshot_api(report, manifest)
    verify_source(api, report)
    assert len(api.calls) == 1  # Authenticate manifest, never require nonexistent Cycles.


@pytest.mark.parametrize("field", ["targets", "source_files", "dependencies"])
def test_passing_report_requires_complete_snapshots(field):
    report, manifest = schema2_report("LREUSE1")
    report[field] = []
    with pytest.raises(PublishError):
        validated(report)
        verify_source(snapshot_api(report, manifest), report)


def test_empty_owner_manifest_authenticated_as_not_ready():
    report, _ = schema2_report("LCYCLE1", "not_ready")
    report["plan"]["files"] = []
    report["plan"]["targets"] = []
    manifest = json.dumps(report["plan"]).encode()
    report["manifest_blob"] = snapshot_response(manifest)["sha"]
    report["manifest_sha256"] = hashlib.sha256(manifest).hexdigest()
    report["source_files"] = []
    report["dependencies"] = []
    report["targets"] = []
    validated(report)
    verify_source(snapshot_api(report, manifest), report)


@pytest.mark.parametrize("status", ["passed", "not_ready"])
def test_manifest_ownership_cannot_be_bypassed_with_failure_status(status):
    report, _ = schema2_report("LWORD1", status)
    report["plan"]["files"] = ["lean/CollatzCandidates/Cycles.lean"]
    report["plan"]["targets"] = ["CollatzCandidates.Cycles"]
    report["targets"] = report["plan"]["targets"]
    report["source_files"][0]["path"] = report["plan"]["files"][0]
    manifest = json.dumps(report["plan"]).encode()
    report["manifest_blob"] = snapshot_response(manifest)["sha"]
    report["manifest_sha256"] = hashlib.sha256(manifest).hexdigest()
    with pytest.raises(PublishError, match="Invalid source manifest"):
        verify_source(snapshot_api(report, manifest), report)


@pytest.mark.parametrize("value", ["main", "d" * 39, "D" * 40, "d" * 40 + "/x"])
def test_dependency_requires_full_sha(value):
    report, _ = schema2_report("LREUSE1")
    report["dependencies"][0]["commit"] = value
    with pytest.raises(PublishError):
        validated(report)


def test_duplicate_dependency_provider_rejected():
    report, _ = schema2_report("LREUSE1")
    report["dependencies"] *= 2
    with pytest.raises(PublishError, match="duplicate dependency provider"):
        validated(report)


def test_reported_plan_must_equal_authenticated_manifest():
    report, manifest = schema2_report()
    report["plan"]["agent"] = "LCYCLE1"
    with pytest.raises(PublishError, match="Reported plan"):
        verify_source(snapshot_api(report, manifest), report)


def test_conflicts_back_off_without_overwrite(report, monkeypatch):
    path, content = validated(report)
    delays = []
    monkeypatch.setattr("tools.publish_lean_cloud_report.time.sleep", delays.append)
    api = FakeApi([ApiError(404), ApiError(409)] * 4 + [ApiError(404), {}])
    publish_report(api, path, content)
    assert delays == [0.25, 0.5, 1.0, 2.0]
    assert all("sha" not in body for method, _, body in api.calls if method == "PUT")


@pytest.mark.parametrize("mode", ["words", "smoke-pass", "smoke-fail"])
def test_schema2_only_supports_candidate_mode(mode):
    report, _ = schema2_report()
    report["mode"] = mode
    with pytest.raises(PublishError, match="unsupported terminal status or mode"):
        validated(report)


@pytest.mark.parametrize("agent", ["LARCH1", "LCHECK1"])
def test_optional_cycle_dependency_uses_trusted_registry(agent):
    report, _ = schema2_report(agent)
    path = "lean/CollatzCandidates/Cycles.lean"
    report["plan"]["dependencies"].append({"agent": "LCYCLE1", "commit": "e" * 40, "files": [path]})
    report["dependencies"].append(
        {
            "agent": "LCYCLE1",
            "commit": "e" * 40,
            "files": [
                {
                    "path": path,
                    "blob": snapshot_response(b"hello")["sha"],
                    "sha256": hashlib.sha256(b"hello").hexdigest(),
                }
            ],
        }
    )
    manifest = json.dumps(report["plan"]).encode()
    report["manifest_blob"] = snapshot_response(manifest)["sha"]
    report["manifest_sha256"] = hashlib.sha256(manifest).hexdigest()
    validated(report)
    verify_source(snapshot_api(report, manifest), report)


@pytest.mark.parametrize("agent", ["LCYCLE2", "LARCH2", "LVERIFY2"])
def test_successor_cannot_publish_under_old_round(agent):
    report, _ = schema2_report(agent)
    report["source_branch"] = f"lean01/{agent.lower()}"
    with pytest.raises(PublishError, match="registered Lean teams"):
        validated(report)
