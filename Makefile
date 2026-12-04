.PHONY: up down logs test test-backend test-web lint typecheck check smoke replay

up:
	docker compose up -d --build --wait

down:
	docker compose down

logs:
	docker compose logs -f --tail=100

test: test-backend test-web

test-backend:
	cd backend && uv run pytest -q

test-web:
	cd web && npm test

lint:
	cd backend && uv run ruff check . && uv run ruff format --check .
	cd web && npm run lint

typecheck:
	cd backend && uv run mypy
	cd web && npm run typecheck

check: lint typecheck test

# Phase 0 acceptance: stack is up, status endpoint answers, web shell is served.
smoke:
	./scripts/smoke.sh

replay:
	@echo "replay arrives in Phase 1 (app/adapters/replay.py)"; exit 1
