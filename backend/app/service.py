from fastapi import HTTPException

from app.models import AssetStatus
from app.repository import AssetRepository
from app.schemas import AssetIn, AssetOut, StatusUpdateIn, TransferIn
from app.transitions import can_transition


class AssetService:
    def __init__(self, repository: AssetRepository) -> None:
        self.repository = repository

    def create(self, payload: AssetIn) -> AssetOut:
        if self.repository.get(payload.id):
            raise HTTPException(status_code=409, detail="Asset already exists")
        created = AssetOut(**payload.model_dump(), status=AssetStatus.AVAILABLE)
        return self.repository.create(created)

    def list_assets(self, limit: int = 50, offset: int = 0) -> list[AssetOut]:
        return self.repository.list_assets(limit=limit, offset=offset)

    def get(self, asset_id: str) -> AssetOut:
        asset = self.repository.get(asset_id)
        if not asset:
            raise HTTPException(status_code=404, detail="Not found")
        return asset

    def update(self, asset_id: str, payload: AssetIn) -> AssetOut:
        asset = self.get(asset_id)
        asset.name = payload.name
        asset.owner = payload.owner
        return self.repository.update(asset)

    def delete(self, asset_id: str) -> None:
        self.get(asset_id)
        self.repository.delete(asset_id)

    def update_status(self, asset_id: str, payload: StatusUpdateIn) -> AssetOut:
        asset = self.get(asset_id)
        if not can_transition(asset.status, payload.status):
            raise HTTPException(status_code=409, detail="Invalid status transition")
        asset.status = payload.status
        return self.repository.update(asset)

    def transfer(self, asset_id: str, payload: TransferIn) -> AssetOut:
        asset = self.get(asset_id)
        if not can_transition(asset.status, AssetStatus.IN_TRANSFER):
            raise HTTPException(status_code=409, detail="Invalid status transition")
        asset.status = AssetStatus.IN_TRANSFER
        asset.owner = payload.to_owner
        asset.status = AssetStatus.AVAILABLE
        return self.repository.update(asset)
