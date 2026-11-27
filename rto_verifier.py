
from dataclasses import dataclass


@dataclass
class RTOResult:
    measured_seconds: float
    target_seconds: float
    passed: bool
    status: str


def verify_rto(measured_seconds, target_seconds):

    if measured_seconds < 0:
        raise ValueError(
            "Restore time cannot be negative."
        )

    if target_seconds <= 0:
        raise ValueError(
            "RTO target must be greater than zero."
        )

    passed = measured_seconds <= target_seconds

    status = "PASS" if passed else "FAIL"

    return RTOResult(
        measured_seconds=round(measured_seconds, 3),
        target_seconds=round(target_seconds, 3),
        passed=passed,
        status=status
    )
