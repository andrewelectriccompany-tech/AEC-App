from app.models import AssetStatus

ALLOWED_TRANSITIONS: dict[AssetStatus, set[AssetStatus]] = {
    AssetStatus.AVAILABLE: {AssetStatus.IN_USE, AssetStatus.IN_TRANSFER, AssetStatus.RETIRED},
    AssetStatus.IN_USE: {AssetStatus.AVAILABLE, AssetStatus.IN_TRANSFER, AssetStatus.RETIRED},
    AssetStatus.IN_TRANSFER: {AssetStatus.AVAILABLE, AssetStatus.IN_USE},
    AssetStatus.RETIRED: set(),
}


def can_transition(current: AssetStatus, target: AssetStatus) -> bool:
    return target in ALLOWED_TRANSITIONS[current]
