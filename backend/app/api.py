from collections.abc import Generator

from fastapi import Depends, FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.auth import Role, create_access_token, require_admin_role, require_role, require_write_role
from app.db import Base, SessionLocal, engine
from app.repository import AssetRepository
from app.schemas import AssetIn, AssetOut, StatusUpdateIn, TokenIn, TokenOut, TransferIn
from app.service import AssetService
from app.settings import settings

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173', 'http://127.0.0.1:5173'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)


def build_error(status_code: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={'error': {'code': code, 'message': message}, 'detail': message},
    )


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    _ = request
    message = str(exc.detail)
    code = message.lower().replace(' ', '_')
    return build_error(exc.status_code, code, message)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    _ = request
    return JSONResponse(
        status_code=422,
        content={
            'error': {'code': 'validation_error', 'message': 'Validation failed'},
            'detail': exc.errors(),
        },
    )


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_service(db: Session = Depends(get_db)) -> AssetService:
    return AssetService(AssetRepository(db))


@app.post('/auth/token', response_model=TokenOut)
def issue_token(payload: TokenIn) -> TokenOut:
    if not settings.allow_dev_token_issuer:
        return build_error(403, 'forbidden', 'Token minting is disabled')
    token = create_access_token(payload.role)
    return TokenOut(access_token=token)


@app.post('/assets', response_model=AssetOut)
def create_asset(
    payload: AssetIn,
    role: Role = Depends(require_role),
    service: AssetService = Depends(get_service),
) -> AssetOut:
    require_write_role(role)
    return service.create(payload)


@app.get('/assets', response_model=list[AssetOut])
def list_assets(
    _: Role = Depends(require_role),
    limit: int = 50,
    offset: int = 0,
    service: AssetService = Depends(get_service),
):
    if limit < 1 or limit > 200:
        return build_error(400, 'invalid_pagination', 'limit must be between 1 and 200')
    if offset < 0:
        return build_error(400, 'invalid_pagination', 'offset must be >= 0')
    return service.list_assets(limit=limit, offset=offset)


@app.get('/assets/{asset_id}', response_model=AssetOut)
def get_asset(
    asset_id: str, _: Role = Depends(require_role), service: AssetService = Depends(get_service)
) -> AssetOut:
    return service.get(asset_id)


@app.put('/assets/{asset_id}', response_model=AssetOut)
def update_asset(
    asset_id: str,
    payload: AssetIn,
    role: Role = Depends(require_role),
    service: AssetService = Depends(get_service),
) -> AssetOut:
    require_write_role(role)
    return service.update(asset_id, payload)


@app.delete('/assets/{asset_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_asset(
    asset_id: str, role: Role = Depends(require_role), service: AssetService = Depends(get_service)
) -> None:
    require_admin_role(role)
    service.delete(asset_id)


@app.patch('/assets/{asset_id}/status', response_model=AssetOut)
def update_status(
    asset_id: str,
    payload: StatusUpdateIn,
    role: Role = Depends(require_role),
    service: AssetService = Depends(get_service),
) -> AssetOut:
    require_write_role(role)
    return service.update_status(asset_id, payload)


@app.post('/assets/{asset_id}/transfer', response_model=AssetOut)
def transfer(
    asset_id: str,
    payload: TransferIn,
    role: Role = Depends(require_role),
    service: AssetService = Depends(get_service),
) -> AssetOut:
    require_write_role(role)
    return service.transfer(asset_id, payload)
