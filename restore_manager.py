
import os
import subprocess
import time
from pathlib import Path


def restore_snapshot(
    repository,
    snapshot_id,
    target_directory,
    password_file=None
):
    target = Path(target_directory).expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()

    if password_file:
        env["RESTIC_PASSWORD_FILE"] = str(
            Path(password_file).expanduser()
        )

    command = [
        "restic",
        "-r", repository,
        "restore", snapshot_id,
        "--target", str(target)
    ]

    start_time = time.perf_counter()

    subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True,
        env=env
    )

    end_time = time.perf_counter()

    restore_time = end_time - start_time

    return restore_time
