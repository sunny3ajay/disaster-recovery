
import os
import subprocess
from pathlib import Path


def get_environment(password_file=None):
    env = os.environ.copy()

    if password_file:
        env["RESTIC_PASSWORD_FILE"] = str(
            Path(password_file).expanduser()
        )

    return env


def create_snapshot(repository, source_directory, password_file=None):
    source = Path(source_directory).expanduser().resolve()

    if not source.is_dir():
        raise NotADirectoryError(
            f"Source directory not found: {source}"
        )

    command = [
        "restic",
        "-r", repository,
        "backup", str(source)
    ]

    result = subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True,
        env=get_environment(password_file)
    )

    return result.stdout


def list_snapshots(repository, password_file=None):
    command = [
        "restic",
        "-r", repository,
        "snapshots",
        "--json"
    ]

    result = subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True,
        env=get_environment(password_file)
    )

    return result.stdout
