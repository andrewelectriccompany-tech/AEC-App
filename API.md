# API Contract

## Authentication
- Preferred: `Authorization: Bearer <JWT>` with `role` claim.
- JWT only (no role-header fallback).

## Roles
- `viewer`: read-only access.
- `editor`: can create/update/status-update/transfer.
- `admin`: all editor capabilities + delete.

## Endpoints

| Method | Path | Role | Body | Success | Error Codes |
|---|---|---|---|---|---|
| POST | `/assets` | editor/admin | `AssetIn` | `200 AssetOut` | 400, 403, 409, 422 |
| GET | `/assets` | viewer/editor/admin | - | `200 AssetOut[]` | 400 |
| GET | `/assets/{asset_id}` | viewer/editor/admin | - | `200 AssetOut` | 400, 404 |
| PUT | `/assets/{asset_id}` | editor/admin | `AssetIn` | `200 AssetOut` | 400, 403, 404, 422 |
| DELETE | `/assets/{asset_id}` | admin | - | `204` | 400, 403, 404 |
| PATCH | `/assets/{asset_id}/status` | editor/admin | `StatusUpdateIn` | `200 AssetOut` | 400, 403, 404, 409, 422 |
| POST | `/assets/{asset_id}/transfer` | editor/admin | `TransferIn` | `200 AssetOut` | 400, 403, 404, 409, 422 |

## Schemas
- `AssetIn`: `{ id: string(min=1), name: string(min=3), owner: string(min=1) }`
- `TransferIn`: `{ to_owner: string(min=1) }`
- `StatusUpdateIn`: `{ status: "available" | "in_use" | "in_transfer" | "retired" }`
- `AssetOut`: `AssetIn + status`


- `ALLOW_DEV_TOKEN_ISSUER` controls whether `/auth/token` is available (dev-only default).
