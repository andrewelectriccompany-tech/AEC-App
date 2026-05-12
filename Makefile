.PHONY: bootstrap

bootstrap:
	cp .env.example .env || true
	$(MAKE) backend-install
	$(MAKE) frontend-install

.PHONY: backend-install backend-lint backend-test frontend-install frontend-lint frontend-test ci-local

backend-install:
	cd backend && python -m pip install -e .[dev]

backend-lint:
	cd backend && ruff check .

backend-test:
	cd backend && pytest --cov=app --cov-report=xml --cov-report=term-missing --cov-fail-under=90

frontend-install:
	cd frontend && npm ci

frontend-lint:
	cd frontend && npm run lint

frontend-test:
	cd frontend && npm run test

ci-local: backend-lint backend-test frontend-lint frontend-test

backend-migrate:
	cd backend && alembic upgrade head

backend-migration-new:
	cd backend && alembic revision --autogenerate -m "new migration"

backend-migrate-down:
	cd backend && alembic downgrade -1
