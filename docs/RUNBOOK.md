# AEC-App Runbook

## Local bootstrap
1. `cp .env.example .env`
2. Set `JWT_SECRET_KEY` (32+ chars)
3. `make backend-install`
4. `make frontend-install`

## Backend checks
- Lint: `make backend-lint`
- Tests + coverage: `make backend-test`

## Frontend checks
- Lint: `make frontend-lint`
- Tests + coverage: `make frontend-test`

## Full local CI equivalent
- `make ci-local`

## Database migrations (Alembic)
- Upgrade: `cd backend && alembic upgrade head`
- Create migration: `cd backend && alembic revision --autogenerate -m "message"`
- Downgrade: `cd backend && alembic downgrade -1`

## Troubleshooting
- `401 Missing credentials`: ensure Bearer token is present.
- `Invalid token`: verify JWT secret/issuer/audience alignment.
- Migration drift: run `cd backend && alembic upgrade head`.
- SQLite lock errors: stop concurrent writers and retry operation.

## Token issuance (dev)
- `curl -X POST http://localhost:8000/auth/token -H "Content-Type: application/json" -d "{"role":"admin"}"`


- `ALLOW_DEV_TOKEN_ISSUER` controls whether `/auth/token` is available (dev-only default).
