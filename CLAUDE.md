# Market Flow Board

Internal, self-hosted NSE F&O market board (Bullish/Bearish strength board, order-block and liquidity zone charts, OI build-up tags, trading journal).

## Read first
- `docs/SPEC.md` is the source of truth. Read it fully before any work.
- `docs/reference/` holds the reference screenshots. Open the relevant images before building any UI screen.
- Build one phase at a time (SPEC: "Build phases for Claude Code"). Stop when the phase's check passes and show the output.

## Hard rules
- Internal use only. Never add sign-up, billing, public sharing or any way for outside users to see market data.
- Never scrape, automate or call the reference product's website. Build only from the spec and the screenshots.
- Do not copy the reference product's name, logo, copy, images, icons or code.
- Never automate a broker login form or store a broker password. Broker access comes only through the official OAuth flow.
- The app never places orders.
- UI labels describe scores (BULLISH, PICK). Never write "buy", "sell" or advice language.
- All engine thresholds live in `backend/config/engine.yaml`, never as magic numbers in code.
- All market-time logic uses `Asia/Kolkata`; the server clock stays UTC.

## Conventions
- Backend: Python 3.12, uv, ruff, mypy --strict, pytest. Engine functions are pure and unit-tested first.
- Frontend: React + TypeScript + Vite + Tailwind. Numbers use JetBrains Mono with tabular-nums and Indian digit grouping.
- Every analytics change needs a test. Replay a recorded session for anything time-based.

## Commands
- First run: `cp .env.example .env && chmod 600 .env`, then set `POSTGRES_PASSWORD`.
- `docker compose up -d` (or `make up`, which also rebuilds and waits for health) : full stack on 127.0.0.1 (web :8080, api :8000, db :5432, redis :6379)
- `make smoke` : Phase 0 check against the running stack (status endpoint, web shell)
- `make test` : backend + frontend tests
- `make lint` / `make typecheck` / `make check` : ruff + eslint / mypy --strict + tsc / all of them
- `make replay SESSION=fixtures/<file> SPEED=10` : run the board on recorded ticks (Phase 1; currently exits with a notice)
- Dev servers: `cd backend && uv run uvicorn app.main:app --reload` and `cd web && npm run dev` (Vite proxies /api and /ws to :8000)
- Behind a TLS-inspecting proxy, pass a CA bundle to image builds: `docker build --secret id=extra_ca,src=<bundle> ...`
