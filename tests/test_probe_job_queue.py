from pathlib import Path
from types import SimpleNamespace

from tools.probe_job_queue import (
    connect,
    get_job,
    insert_job,
    parse_progress,
    run_job,
)


def test_parse_progress_accepts_fraction_and_percent() -> None:
    assert parse_progress("PROGRESS 25/100") == (25.0, "25/100")
    assert parse_progress("progress=12.5") == (12.5, "12.5%")
    assert parse_progress("done 99%") == (99.0, "99.0%")


def test_insert_job_creates_log_path(tmp_path: Path) -> None:
    db = tmp_path / "jobs.sqlite"
    connection = connect(db)

    job = insert_job(
        connection,
        name="demo",
        command="echo demo",
        cwd=tmp_path,
        log_dir=tmp_path / "logs",
    )

    assert job.id == 1
    assert job.status == "queued"
    assert job.log_path.endswith("job_00001.log")


def test_run_job_executes_command_and_updates_status(tmp_path: Path) -> None:
    db = tmp_path / "jobs.sqlite"
    connection = connect(db)
    job = insert_job(
        connection,
        name="demo",
        command="printf 'PROGRESS 1/2\\nPROGRESS 2/2\\n'",
        cwd=tmp_path,
        log_dir=tmp_path / "logs",
    )

    run_job(SimpleNamespace(db=db, job_id=job.id))
    updated = get_job(connection, job.id)

    assert updated.status == "succeeded"
    assert updated.exit_code == 0
    assert updated.progress == 100.0
    assert "PROGRESS 2/2" in Path(updated.log_path).read_text()
