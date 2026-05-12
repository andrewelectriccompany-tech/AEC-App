import pytest

from app.models import AssetStatus
from app.transitions import can_transition


@pytest.mark.parametrize(
    ("current", "target", "allowed"),
    [
        (AssetStatus.AVAILABLE, AssetStatus.IN_USE, True),
        (AssetStatus.AVAILABLE, AssetStatus.IN_TRANSFER, True),
        (AssetStatus.AVAILABLE, AssetStatus.RETIRED, True),
        (AssetStatus.AVAILABLE, AssetStatus.AVAILABLE, False),
        (AssetStatus.IN_USE, AssetStatus.AVAILABLE, True),
        (AssetStatus.IN_USE, AssetStatus.IN_TRANSFER, True),
        (AssetStatus.IN_USE, AssetStatus.RETIRED, True),
        (AssetStatus.IN_USE, AssetStatus.IN_USE, False),
        (AssetStatus.IN_TRANSFER, AssetStatus.AVAILABLE, True),
        (AssetStatus.IN_TRANSFER, AssetStatus.IN_USE, True),
        (AssetStatus.IN_TRANSFER, AssetStatus.RETIRED, False),
        (AssetStatus.RETIRED, AssetStatus.AVAILABLE, False),
        (AssetStatus.RETIRED, AssetStatus.IN_USE, False),
    ],
)
def test_status_transition_matrix(current: AssetStatus, target: AssetStatus, allowed: bool) -> None:
    assert can_transition(current, target) is allowed
