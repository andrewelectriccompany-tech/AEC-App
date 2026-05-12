# AEC-App
App for tracking all AECI Assets

## Recommended repository layout
- `backend/`: Python API/domain code and tests
- `frontend/`: React UI code and tests
- `.github/workflows/`: CI pipelines

## Local setup
- Copy env template: `cp .env.example .env`
- Set `JWT_SECRET_KEY` in your environment (32+ chars).
- Backend install: `make backend-install`
- Frontend install: `make frontend-install`

## Definition of Done
Before merging any change, all of the following must pass:

- [ ] Backend lint command(s) executed successfully.
- [ ] Backend unit/integration test command(s) executed successfully.
- [ ] Frontend lint command(s) executed successfully.
- [ ] Frontend unit/integration test command(s) executed successfully.
- [ ] CI is green for both `push` and `pull_request`.

### Required project commands
- Backend lint: `make backend-lint`
- Backend tests: `make backend-test`
- Frontend lint: `make frontend-lint`
- Frontend tests: `make frontend-test`
- Full local CI-equivalent run: `make ci-local`

## API contract
See `API.md` for endpoint, role, schema, and error-code details.


## Database
- Default runtime DB: SQLite (`backend/aec_app.db`) via SQLAlchemy.
- Initial migration SQL: `backend/migrations/0001_create_assets.sql`.


## Operational docs
- Runbook: `docs/RUNBOOK.md`


## Live app run (backend + frontend)
1. `cp .env.example .env`
2. Start backend: `cd backend && APP_ENV=dev uvicorn app.api:app --reload`
3. (Optional) Get token: `curl -X POST http://localhost:8000/auth/token -H "Content-Type: application/json" -d "{"role":"admin"}"`
4. Start frontend: `cd frontend && npm run dev`


- `ALLOW_DEV_TOKEN_ISSUER` controls whether `/auth/token` is available (dev-only default).
