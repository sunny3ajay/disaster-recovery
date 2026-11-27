
import argparse
import json
import sys

from backup_manager import (
    create_snapshot,
    list_snapshots
)

from restore_manager import restore_snapshot

from rto_verifier import verify_rto


def main():

    parser = argparse.ArgumentParser(
        description="Disaster Recovery RTO Verification"
    )

    parser.add_argument("--repo", required=True)
    parser.add_argument("--source")
    parser.add_argument("--snapshot", default="latest")
    parser.add_argument("--restore-to", required=True)
    parser.add_argument("--rto", required=True, type=float)
    parser.add_argument("--password-file")

    parser.add_argument(
        "--skip-backup",
        action="store_true"
    )

    args = parser.parse_args()

    try:

        # Step 1: Create backup
        if not args.skip_backup:

            if not args.source:
                raise ValueError(
                    "Source directory is required."
                )

            print("\nCreating backup...")

            output = create_snapshot(
                args.repo,
                args.source,
                args.password_file
            )

            print(output)

        # Step 2: Get available snapshots
        print("\nChecking available snapshots...")

        snapshots_text = list_snapshots(
            args.repo,
            args.password_file
        )

        snapshots = json.loads(snapshots_text)

        if not snapshots:
            raise RuntimeError(
                "No backup snapshots found."
            )

        print("Snapshots found:", len(snapshots))

        # Step 3: Restore backup and measure time
        print("\nStarting recovery...")

        restore_time = restore_snapshot(
            args.repo,
            args.snapshot,
            args.restore_to,
            args.password_file
        )

        # Step 4: Verify RTO
        result = verify_rto(
            restore_time,
            args.rto
        )

        # Step 5: Display result
        print("\n===== RECOVERY VERIFICATION =====")

        print(
            f"Measured Restore Time: "
            f"{result.measured_seconds} seconds"
        )

        print(
            f"Required RTO: "
            f"{result.target_seconds} seconds"
        )

        print(
            f"Verification Result: "
            f"{result.status}"
        )

        print("=================================")

        return 0 if result.passed else 2

    except Exception as error:

        print("\nERROR:", error, file=sys.stderr)

        return 1


if __name__ == "__main__":
    sys.exit(main())
