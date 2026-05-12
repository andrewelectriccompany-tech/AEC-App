from dataclasses import dataclass
from enum import Enum


class AssetStatus(str, Enum):
    AVAILABLE = "available"
    IN_USE = "in_use"
    IN_TRANSFER = "in_transfer"
    RETIRED = "retired"


@dataclass
class Asset:
    id: str
    name: str
    owner: str
    status: AssetStatus = AssetStatus.AVAILABLE

    def validate(self) -> None:
        if not self.id.strip():
            raise ValueError("Asset id is required")
        if len(self.name.strip()) < 3:
            raise ValueError("Asset name must be at least 3 characters")
        if not self.owner.strip():
            raise ValueError("Asset owner is required")
