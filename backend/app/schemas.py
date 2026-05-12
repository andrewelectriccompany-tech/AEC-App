from pydantic import BaseModel, Field

from app.models import AssetStatus


class AssetIn(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=3)
    owner: str = Field(min_length=1)


class TransferIn(BaseModel):
    to_owner: str = Field(min_length=1)


class StatusUpdateIn(BaseModel):
    status: AssetStatus


class TokenIn(BaseModel):
    role: str = Field(pattern='^(admin|editor|viewer)$')


class TokenOut(BaseModel):
    access_token: str
    token_type: str = 'bearer'


class AssetOut(AssetIn):
    status: AssetStatus
