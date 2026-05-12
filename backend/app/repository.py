from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db_models import AssetRecord
from app.models import AssetStatus
from app.schemas import AssetOut


class AssetRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def list_assets(self, limit: int = 50, offset: int = 0) -> list[AssetOut]:
        stmt = select(AssetRecord).order_by(AssetRecord.id).offset(offset).limit(limit)
        rows = self.session.scalars(stmt).all()
        return [
            AssetOut(id=r.id, name=r.name, owner=r.owner, status=AssetStatus(r.status))
            for r in rows
        ]

    def get(self, asset_id: str) -> AssetOut | None:
        row = self.session.get(AssetRecord, asset_id)
        if not row:
            return None
        return AssetOut(id=row.id, name=row.name, owner=row.owner, status=AssetStatus(row.status))

    def create(self, asset: AssetOut) -> AssetOut:
        row = AssetRecord(
            id=asset.id,
            name=asset.name,
            owner=asset.owner,
            status=asset.status.value,
        )
        self.session.add(row)
        self.session.commit()
        return asset

    def update(self, asset: AssetOut) -> AssetOut:
        row = self.session.get(AssetRecord, asset.id)
        if not row:
            return asset
        row.name = asset.name
        row.owner = asset.owner
        row.status = asset.status.value
        self.session.commit()
        return asset

    def delete(self, asset_id: str) -> None:
        row = self.session.get(AssetRecord, asset_id)
        if row:
            self.session.delete(row)
            self.session.commit()
