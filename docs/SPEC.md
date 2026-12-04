# Market Flow Board: Build and Deployment Spec

Dec 4, 2026

## Purpose, scope and ground rules

Build an internal, self-hosted F&O market board that matches the reference app's layout and features: a live Bullish/Bearish board for every NSE F&O stock, order-block and liquidity zones on charts, open-interest build-up tags, and a trading journal. "Market Flow Board" is a working name; rename it freely.

**Ground rules Claude Code must follow**

- **Internal use only.** Market data comes from the operator's own broker API account. The app must not be offered to outside or paying users. Brokers forbid redistributing API data, and NSE charges separate vendor licences for public display (see Risks).
- **Same layout and behaviour, original identity.** Reproduce structure, information density and interactions from the reference screenshots. Do not copy the reference product's name, logo, marketing copy, images, icons or front-end code. Use our own name, logo and an open-source font pair.
- **No advice language.** The UI shows computed data. Labels like "Bullish" describe a score, not a recommendation. Keep a footer disclaimer.
- **Single operator first.** One admin login (plus optional invited teammates on the same network). No billing, no sign-up flow.

**How to use this doc with Claude Code**

1. Save this doc as `docs/SPEC.md` in a new repo, and copy the reference images into `docs/reference/`.
2. Tell Claude Code: "Read docs/SPEC.md and build Phase 0. Stop at each phase's acceptance criteria and show me the result."
3. Run one phase per session. Phases are in the Build phases section; each ends with checks Claude Code must pass before moving on.

## Reference product teardown

The reference app has six member screens and one engine: every F&O stock is scored every minute, split into Bullish and Bearish, and the top names get zone charts. This teardown comes from the operator's two logged-in screenshots, the public site's product images, its FAQ and its changelog (v1.0 Mar 2026 to v2.9 Oct 2026). Screens behind login that were not visible are marked as inferred.

| # | Screen | What it shows | Reference image |
| --- | --- | --- | --- |
| 1 | Market X-Ray (main terminal) | Market pulse strip, sector list, strength-path fan, ranked Bullish/Bearish card columns, top-3 detail cards per side | `01-market-xray-desktop.png`, `02-market-pulse-sectors.jpg` |
| 2 | Board cards | Per-stock card: symbol, % change, rank badge, last-price pill, split volume profile, OB band | `04-board-card-volume-profile.jpg`, `05-board-mobile-overview.jpg` |
| 3 | Zone chart (popup / sheet) | 1-min candles, VWAP, order-block boxes, numbered S/R levels, liquidity lines, stats header | `03a` to `03d` |
| 4 | Home | Day's top picks, market status, breadth bar; hover/tap a pick opens the zone chart (inferred from changelog) | none |
| 5 | Trading Journal | KPIs, cumulative P&L and drawdown, daily heatmap, monthly P&L, win/loss donut, P&L by setup, weekday, symbol, habits, trade table | `06-trading-journal.png` |
| 6 | Learning videos, Community, Feedback, Settings | Video lessons with progress; moderated posts; feedback form; theme and account | none (out of scope for v1) |

![Market X-Ray](reference/01-market-xray-desktop.png)

*01: Market X-Ray, operator's own screenshot (values blurred).*

### 1. Market X-Ray, left to right

- **Pulse strip (top):** every F&O stock as a dot placed on its day % change, axis about −4% to +4%. Red left, green right. Labels: lagging sector with its %, leading sector with its %, and counts "Bullish 130 / Bearish 80".
- **Sector rail (left):** sectors sorted by average % move, each with a segmented breadth bar (green segments = advancing stocks, red = declining).
- **Strength fan (centre):** one thin line per stock, its strength score through the day, starting from a single origin at the open. Green paths fan up, red paths fan down. A dotted heat grid sits behind them. Faint horizontal guides at score levels (+1, +2, +3, +5).
- **Funnel gate:** the fan converges into a bracketed column on each side, then splits by curves into card columns. This is decorative flow, not data.
- **Card columns:** up to four columns of ranked cards per side. Each card carries an OI tag: LONG BUILD-UP, SHORT COVERING, SHORT BUILD-UP, LONG UNWINDING.
- **Top-3 detail cards (right):** big BULLISH or BEARISH badge, conviction ring, mini chart with R1/R2/S1, and a row of Zone, Support, Resistance, R:R and Risk values with a range slider.
- **Breadth bar:** count of up vs down F&O stocks, refreshed every minute (changelog v2.4).

![Pulse strip and sector rail](reference/02-market-pulse-sectors.jpg)

*02: Pulse strip, sector rail and strength fan (public product image).*

### 2. Board card (compact)

- Symbol, % change, two-letter avatar, five-dot conviction meter, rank badge (01, 02, ...).
- Background is a horizontal volume-at-price profile: green bars from the left for buy-side volume, red bars from the right for sell-side volume.
- Highlighted band = the active order-block zone; hatched band = an older zone; white pill with dashed line = last price.
- Rank-change marker: places moved since the previous minute; a short highlight when a stock enters the top ten (changelog v2.1).

![Board cards](reference/04-board-card-volume-profile.jpg)

*04: Board cards with rank badges, last-price pills and volume-profile backgrounds.*

### 3. Zone chart and stats header

Header fields seen on the bullish IREDA example: price ₹113.22, change +2.82% (+3.11), sector NBFC, sparkline, and these stats:

| Field | Example (bullish) | Example (bearish) | Meaning |
| --- | --- | --- | --- |
| RANK | p99.8 · #1/130 | p0.2 · #1/80 | Strength percentile, rank within its side |
| CONV | 97 ●●●●● | 97 ●●●●● | Conviction score 0 to 100, shown as five dots |
| VWAP | 113.01 | 847.14 | Session VWAP |
| OB | 112.75–113.27 | 840.95–843.95 | Active order-block range |
| Z/S1 or Z/R1 | 113.20 · 112.70 | 839.85 · 844.40 | Zone entry · invalidation level |
| R1/R2 or S1/S2 | 113.95 · 114.55 | 832.00 · 827.10 | Targets |
| R:R | 1:2.7 | 1:2.8 | Checked: (114.55 − 113.20) ÷ (113.20 − 112.70) = 2.7 |
| RULE | PICK · BULLISH #1 | PICK · BEARISH #1 | Rule that put it on the board |

Chart layers, bottom to top: dark grid with time axis 10:00 to 15:00; earlier order-block boxes, each drawn only over its own part of the day (v2.8); short liquidity lines at swing highs and lows; numbered levels behind the setup (S1 to S4 under a bullish setup, R1 to R4 over a bearish one, up to three extra levels per v2.9); dashed VWAP; 1-minute candles; the current zone box labelled "OB Z \<price>"; a glowing dot on the last price. Only the current setup carries labels.

![Bullish zone chart header](reference/03a-zone-chart-bullish-header.jpg)

See also `reference/03b-zone-chart-bullish-levels.jpg`.

*03a: Bullish card header and the top of its zone chart.*

![Bearish zone chart](reference/03d-zone-chart-bearish-levels.jpg)

See also `reference/03c-zone-chart-bearish.jpg`.

*03d: Bearish zone chart: R1 to R4 above, S1 and S2 targets below, dashed VWAP.*

### 4. Trading journal

Filters (This month, Last 30 days, This FY, All time) and date range. KPIs: net P&L, trade count, wins, fees, long vs short split, win rate, profit factor, expectancy, average win/loss, max drawdown, best and worst day, current streak. Charts: cumulative P&L line with drawdown line, daily P&L heatmap (weekday × week), monthly P&L bars, wins vs losses donut, P&L by setup, P&L by weekday, top symbols, habits and mistakes (Followed plan, Disciplined, Early exit, Revenge, Late entry, Oversized, FOMO). Trade table: date, symbol with Long/Short tag, quantity, entry → exit, P&L, setup, tags, View. Trades take From and To dates (v2.6).

![Trading journal](reference/06-trading-journal.png)

*06: Trading Journal, operator's own screenshot (values blurred).*

### Behaviour rules from the FAQ and changelog

- Live 09:15 to 15:30 IST on trading days; rankings settle after the first few minutes.
- Recalculated within seconds of each minute's close; opening later backfills the session so far.
- Holidays show the last session's closing board with a "Market holiday" label; special sessions such as Muhurat use their own timings.
- Historical prices are adjusted for splits and bonuses before the average daily range is computed.
- Light and dark themes; full mobile layout with stacked boards and a bottom-sheet chart.

## Open-source building blocks

No open-source project replicates the whole reference app, but four MIT or Apache projects cover most of the hard parts: order-block maths, charting, broker plumbing and journal analytics. Star counts were read from GitHub pages or trackers on 4 Dec 2026.

| Repo | Use it for | Licence | Signal | Verdict |
| --- | --- | --- | --- | --- |
| [joshyattridge/smart-money-concepts](https://github.com/joshyattridge/smart-money-concepts) | Swing highs/lows, order blocks, liquidity, BOS/CHoCH, FVG on pandas OHLC | MIT | \~2.1k stars | **Use.** Wrap `swing_highs_lows`, `ob`, `liquidity`; tune for 1-min bars; pin the version |
| [pyvsmc](https://pypi.org/project/pyvsmc/) | Same concepts in NumPy/Numba + Polars, faster | MIT | PyPI package | **Fallback** if the pandas library is too slow for 200 stocks every minute |
| [tradingview/lightweight-charts](https://github.com/tradingview/lightweight-charts) | Candles, VWAP line, zone boxes via plugin primitives | Apache-2.0 | npm v5 | **Use.** Must show TradingView attribution (licence term) |
| [marketcalls/openalgo](https://github.com/marketcalls/openalgo) | One API over 36 Indian brokers; ZeroMQ WebSocket proxy on port 8765; historical data | AGPL-3.0 | \~2.9k stars, 1.4k forks | **Study, optional.** Read its broker adapters; run it as a sidecar only if you need more than one broker |
| [LuxAlgo/trade-journal](https://github.com/LuxAlgo/trade-journal) | Self-hosted journal: broker fill matching into round trips, P&L calendar, analytics, SQLite | MIT | \~656 stars | **Reference** for journal metrics and round-trip matching |
| [khata-dev/khata](https://github.com/khata-dev/khata) | Indian-market journal: FIFO round trips, recomputes STT, stamp duty, exchange, SEBI fee, GST | Apache-2.0 | Alpha, 3 stars | **Reference** for Indian charges logic only |
| [Eleven-Trading/TradeNote](https://github.com/Eleven-Trading/TradeNote) | Mature self-hosted journal UI | GPL-3.0 | \~958 stars | **Ideas only.** GPL and MongoDB don't fit this stack |

Notes for Claude Code:

- The `ob()` function marks an order block's top, bottom, volume and a strength percentage, and `liquidity()` groups swing highs or lows within a `range_percent` band. Both take the output of `swing_highs_lows()`. Treat them as a baseline and keep our own rules (Analytics engine section) as the source of truth.
- Lightweight Charts plugins come in two kinds, custom series and drawing primitives. Zone boxes, level lines and labels are drawing primitives.
- OpenAlgo is AGPL-3.0. Unmodified internal use is the low-risk path; do not copy its code into this repo.

## System architecture and tech stack

Four app containers on one small server, plus Redis, PostgreSQL and Caddy: an ingest worker that holds the broker WebSocket, a compute worker that runs the engine every minute, an API that serves REST and pushes snapshots to browsers, and a React front end. Redis carries live state between them; PostgreSQL with TimescaleDB stores candles, snapshots and the journal.

```mermaid
flowchart LR
  broker[Broker feed: Kite or Upstox WebSocket] --> ingest
  replay[Recorded ticks: replay for tests] -.-> ingest
  subgraph server[Server: Docker Compose, Tailscale only]
    ingest[Ingest worker: ticks to 1-min bars, OI, buy/sell volume] --> redis[(Redis: latest bars, snapshot pub/sub)]
    redis --> engine[Engine worker: runs at :02 each minute]
    engine --> redis
    engine --> pg[(PostgreSQL + TimescaleDB: bars, snapshots, journal)]
    redis --> api[API: FastAPI REST + WebSocket]
    api <--> pg
    api --> caddy[Caddy HTTPS]
  end
  caddy <--> browser[Browser: React web app]
```

Ticks flow left to right into Redis; the engine reads bars from Redis, publishes the snapshot back to it, and is the only process that writes market data to Postgres. The browser talks only to Caddy. The dashed line is replay mode.

| Layer | Choice | Why |
| --- | --- | --- |
| Language (backend) | Python 3.12, asyncio | Broker SDKs and the SMC library are Python |
| API | FastAPI + Uvicorn, native WebSockets | Async, typed models, OpenAPI docs for free |
| Live state + fan-out | Redis 7 (hashes for latest state, pub/sub for minute snapshots) | Decouples ingest, compute and API |
| Storage | PostgreSQL 16 + TimescaleDB (hypertables for minute bars and snapshots) | Time-series queries and compression in plain SQL |
| Compute | pandas/NumPy, smartmoneyconcepts; Polars or pyvsmc if profiling demands | One recompute of \~200 stocks must finish in under 3 s |
| Scheduling | APScheduler inside the workers, IST timezone, holiday-aware | Pre-open jobs, minute ticks, end-of-day jobs |
| Front end | React 18 + TypeScript + Vite, Tailwind CSS, Zustand for state, TanStack Query for REST | Fast, simple, well known to Claude Code |
| Charts | Lightweight Charts v5 (price), D3 + HTML Canvas (X-Ray fan, pulse strip, volume-profile cards), Apache ECharts (journal) | Canvas handles 200 animated paths; ECharts has calendar heatmaps |
| Fonts | Inter Tight (UI) + JetBrains Mono (numbers), both SIL OFL | Dense terminal look with tabular figures |
| Auth | Single admin account, Argon2 password hash, session cookie; optional TOTP | Internal tool, no sign-up |
| Network access | Tailscale or Cloudflare Access in front of Caddy (HTTPS) | Keeps the app off the public internet |
| Packaging | Docker Compose, images on GitHub Container Registry | One-command deploy |

Process rules:

- **Ingest worker** (`ingest`): one broker session, subscribes to every spot and near-month futures token, builds 1-minute bars in memory, writes the latest tick per token to Redis, pushes closed bars to Redis. Reconnects with backoff and re-subscribes.
- **Compute worker** (`engine`): wakes 2 s after each minute closes, reads bars from Redis, runs the engine, persists the closed bars and one snapshot per stock to Postgres (it is the only market-data writer) and publishes the whole board to Redis channel `snapshot.minute`.
- **API** (`api`): REST for history and detail, one WebSocket per browser. Relays `snapshot.minute` and throttled last-price ticks (at most 1 per second per visible symbol).
- **Replay mode**: `ingest` can read a recorded tick file instead of the broker, at 1× to 60× speed. Development and tests run outside market hours this way.

## Market data layer

Build against a broker-neutral interface and ship Zerodha Kite Connect first: its paid plan includes live WebSocket data and historical candles, sends open interest in full mode, and allows 3 connections of 3,000 instruments each, far above our \~420 tokens. Upstox is the second adapter for a free alternative.

|  | Zerodha Kite Connect | Upstox API |
| --- | --- | --- |
| Cost | ₹500 per month per app ([pricing](https://support.zerodha.com/category/trading-and-markets/general-kite/kite-api/articles/historical-data-and-live-market-data-payment-plan)) | Trading and data APIs listed as free ([page](https://upstox.com/trading-api/)); a staff reply says the V3 feed needs the Plus plan ([thread](https://community.upstox.com/t/request-to-enable-market-data-feed-v3-read-scope-on-my-app/9524)) |
| Stream limits | 3,000 instruments per connection, up to 3 connections per key ([docs](https://kite.trade/docs/connect/v3/websocket/)) | Full mode: 2,000 or 1,500 instrument keys depending on plan ([docs](https://upstox.com/developer/api-documentation/v3/get-market-data-feed)) |
| Open interest | `oi`, `oi_day_high`, `oi_day_low` on futures in full mode | `oi` field in full or option-greeks mode |
| Historical | Included in the paid plan | Historical candle API |
| Usage rule | Data must not be displayed on external platforms ([FAQ](https://support.zerodha.com/category/trading-and-markets/general-kite/kite-api/articles/kite-connect-api-faqs)) | Check Upstox's API terms before giving anyone else access |

### Adapter interface

```python
class BrokerAdapter(Protocol):
    name: str
    async def login_url(self) -> str: ...                      # OAuth start
    async def complete_login(self, request_token: str) -> Session: ...
    async def instruments(self) -> list[Instrument]: ...       # full master, refreshed daily 08:30 IST
    async def daily_bars(self, token: int, days: int) -> list[Bar]: ...
    async def minute_bars(self, token: int, start: datetime, end: datetime) -> list[Bar]: ...
    async def stream(self, tokens: list[int], on_tick: Callable[[Tick], None]) -> None: ...

@dataclass
class Tick:
    token: int; ts: datetime; ltp: float; volume_cum: int
    oi: int | None; buy_qty: int | None; sell_qty: int | None
```

Add `adapters/kite.py` first, then `adapters/upstox.py`, then `adapters/replay.py` (reads `.ticks.jsonl.zst` files).

### Instrument universe

1. At 08:30 IST pull the instrument master. The universe is every underlying with a stock future on NFO (exclude index futures). Expect about 200 names; never hard-code the count.
2. For each underlying keep two tokens: the NSE cash-market token (price, volume, VWAP, charts) and the nearest-expiry future (OI). Roll to the next expiry on expiry day after 15:30.
3. Add index tokens for NIFTY 50, NIFTY BANK and INDIA VIX for the header.
4. Sector map: `data/sectors.csv` with `symbol,sector`, seeded once from NSE sectoral index constituents and edited by hand. Unknown symbols go to "Others".

### Daily login

Broker access tokens expire every day. Build a "Connect broker" button in Settings that starts OAuth and stores the token encrypted (Fernet key from env). Send a Telegram or email alert at 08:45 IST if no valid token exists. Never automate the broker login form or store the broker password.

### Ticks to bars

- Bars are keyed by the IST minute of the exchange timestamp. Bar volume = cumulative volume now minus cumulative volume at the previous bar close.
- Buy/sell volume split uses the tick rule: volume on an uptick counts as buy, on a downtick as sell, unchanged keeps the last side. This feeds the card volume profiles.
- Futures bars carry `oi_close` (last OI in the minute).
- At minute close plus 1.5 s, closed bars go to Redis (`bars:{symbol}` capped list of 400); the engine persists them to Postgres in one batch.
- If a token sends no tick in a minute, carry the close forward with zero volume.

### History and backfill

- 08:40 IST: fetch 60 calendar days of daily bars per symbol for the average daily move. Skip any day whose range is more than 4× the median range; this guards against unadjusted splits and bonuses.
- On a cold start during market hours, fetch today's 1-minute bars from 09:15 so the board is full within seconds.
- 15:45 IST: persist the day and store the closing board for holiday display.

### Calendar

`data/calendar/2026.json` and `2027.json` list trading holidays and special sessions (for example Muhurat) with their open and close times. Market states: `pre_open`, `open`, `closed`, `holiday`. A holiday shows the last closing board with a "Market holiday" label.

## Analytics engine

The engine is one pure function, `compute(inputs) -> BoardSnapshot`, run 2 s after every minute close. Only the strength score copies the reference app's published formula; conviction, zones, levels and the rule label are our own definitions, because the reference does not publish them. Every threshold below lives in `config/engine.yaml` so it can be tuned without code changes.

### 1. Average daily move (ADM)

Frozen at 09:16 IST for the day, from completed sessions in the last 50 calendar days, after removing outlier days (range above 4× the median).

```latex
\mathrm{ADM} = \frac{1}{n}\sum_{d=1}^{n} \left(H_d - L_d\right)
```

### 2. Strength score and side

O is today's open, H and L the day's high and low so far, P the last price.

```latex
u = H - O, \qquad v = O - L
```

```latex
\text{score} = \begin{cases} \dfrac{P - O}{\mathrm{ADM}} & \text{if } u > 2v \text{ and } P > O \\[6pt] \dfrac{P - O}{\mathrm{ADM}} & \text{if } v > 2u \text{ and } P < O \\[6pt] 0 & \text{otherwise} \end{cases}
```

- Side: Bullish if score > 0, Bearish if score < 0, Choppy if 0. Choppy stocks are hidden from the boards.
- Rank: within its side by the size of the score, largest first. Percentile: the score's percentile across the whole universe (top bullish near p99.8, top bearish near p0.2).
- Open question: the reference says "one-directional move from the open". We use the current displacement (P − O), which falls when a move fades. `strength_numerator: extent` switches to H − O or O − L.
- Keep every stock's score for every minute; the X-Ray fan draws these paths.

### 3. Open-interest build-up

From the near-month future: ΔP% against the previous close, ΔOI% against the previous day's closing OI. A move counts only if |ΔOI%| ≥ 0.5 and |ΔP%| ≥ 0.1 (configurable); otherwise the tag is Neutral.

| Price | OI | Tag | Colour |
| --- | --- | --- | --- |
| Up | Up | LONG BUILD-UP | Bull green |
| Up | Down | SHORT COVERING | Light green |
| Down | Up | SHORT BUILD-UP | Bear red |
| Down | Down | LONG UNWINDING | Orange |

Also store a 15-minute version (same rules over the last 15 bars) for the chart sidebar.

### 4. VWAP, sectors, breadth

- VWAP from 09:15 using typical price (H + L + C) ÷ 3 per 1-minute bar.
- Sector rows: average % change, average score, and advancing vs declining counts. Leading sector = highest average % change; lagging = lowest.
- Breadth: count of universe stocks up vs down on the day, plus Bullish and Bearish counts.
- Rank change: places moved since the previous minute; flag a stock entering the top 10 on its side.

### 5. Swings, order blocks and liquidity (1-minute bars)

1. **Swings:** a bar is a swing high if its high is the highest of 5 bars on each side (`swing_length = 5`), mirrored for swing lows. Confirmation lags 5 minutes; that is expected.
2. **Bullish order block:** when a close breaks above the latest unbroken swing high, take the last down candle (close < open) before the impulse. Zone = that candle's low to high. It is mitigated when a later bar closes below the zone low.
3. **Bearish order block:** mirror image, using the last up candle before a break of the latest swing low.
4. **Active setup:** the newest unmitigated order block on the stock's side, formed after 09:20. Older blocks stay on the chart, each drawn only over its own lifetime.
5. **Liquidity:** two or more swing highs (or lows) within 0.1 × ADM of each other form a liquidity level. Draw it from the first swing to the bar that sweeps it, or to now.

Start from `smc.swing_highs_lows`, `smc.ob` and `smc.liquidity`, then enforce the rules above in our own wrapper with unit tests.

### 6. Zone, levels and reward-to-risk

For a bullish setup (mirror everything for bearish):

- **Z (entry)** = the open of the order-block candle, which is the top of its body.
- **Support candidates below Z:** lows of older unmitigated bullish blocks, swing lows, liquidity lows, previous day low. Merge any within 0.1 × ADM, sort nearest first, keep 4 as S1 to S4.
- **Stop** = S1. If none lies within 1 × ADM, use the zone low minus 0.1 × ADM.
- **Target candidates above price:** swing highs, liquidity highs, day high, previous day high. Merge and keep 2 as R1 and R2.
- Bearish setups swap roles: R1 to R4 above are resistance and R1 is the stop; S1 and S2 below are targets.

```latex
\text{R:R}_{\text{bull}} = \frac{R_2 - Z}{Z - S_1}, \qquad \text{R:R}_{\text{bear}} = \frac{Z - S_2}{R_1 - Z}, \qquad \text{Risk\%} = \frac{|Z - \text{stop}|}{Z} \times 100
```

Check against the reference examples: (114.55 − 113.20) ÷ (113.20 − 112.70) = 2.7 and (839.85 − 827.10) ÷ (844.40 − 839.85) = 2.8. These two cases become unit tests. If R2 is missing, use R1.

### 7. Conviction (0 to 100) and the rule label

```latex
\text{CONV} = 100 \times \left(0.40\,S + 0.20\,O + 0.15\,V + 0.15\,C + 0.10\,T\right)
```

- S = strength percentile within its side, 0 to 1.
- O = 1 for build-up in the trade's direction (long build-up when bullish, short build-up when bearish), 0.5 for covering or unwinding in that direction, else 0.
- V = 1 if price is on the trend side of VWAP, else 0.
- C = 1 if the sector's average score has the same sign, 0.5 if the sector is flat, else 0.
- T = 1 if an active setup exists with R:R ≥ 1.5, else 0.
- Dots on cards = CONV ÷ 20, rounded.
- Rule label: "PICK · BULLISH #n" for the top 3 on a side with CONV ≥ 60 and T = 1. Everything else on the board is "WATCH". The label describes the score only; never use "buy" or "sell".

### 8. Card volume profile

Split the day's range into 40 price bins and add each bar's buy and sell volume (tick rule) to the bin holding its close. Cards draw buy bars from the left, sell bars from the right, and highlight the bins covered by the active zone.

### Snapshot shape

```json
{"ts":"2026-12-04T10:31:00+05:30","market":"open",
 "breadth":{"up":131,"down":79,"bull":118,"bear":64},
 "sectors":[{"name":"REALTY","chg":1.12,"score":0.84,"adv":7,"dec":2}],
 "stocks":[{"sym":"IREDA","sector":"NBFC","ltp":113.22,"chg":2.82,"score":3.41,
   "side":"bull","rank":1,"rank_delta":2,"pctl":99.8,"conv":97,"oi_tag":"LONG_BUILDUP",
   "vwap":113.01,"ob":[112.75,113.27],"z":113.20,"stop":112.70,"targets":[113.95,114.55],
   "levels":{"S":[112.70,111.91,110.95,109.75],"R":[113.95,114.55]},"rr":2.7,"risk_pct":0.44,
   "rule":"PICK_BULL_1","vp":{"lo":109.6,"hi":114.9,"buy":[...40],"sell":[...40]}}]}
```

The numbers are illustrative, apart from the levels copied from the reference card.

## UI specification

Match the reference screenshots for layout, density and motion: a near-black terminal, green above the centre line and red below, numbers in a monospaced face. Build the design tokens and components first; every screen is made from them. The reference images are in `docs/reference/`. Claude Code should open them before building each screen.

### Design tokens (dark theme, sampled by eye from the screenshots)

| Token | Value | Use |
| --- | --- | --- |
| `--bg` | #07090D | Page |
| `--surface-1` / `--surface-2` | #0B0F15 / #111722 | Panels / cards |
| `--border` | #1B2330 | 1 px borders, grid lines |
| `--text` / `--text-muted` | #E6EDF3 / #8B96A5 | Primary / labels |
| `--bull` / `--bull-soft` | #1FD98A / rgba(31,217,138,0.14) | Bullish lines, badges, fills |
| `--bear` / `--bear-soft` | #FF4D5E / rgba(255,77,94,0.14) | Bearish |
| `--level` | #F5B53D | Numbered S/R labels and dashed levels |
| `--vwap` | #5B8CFF, dashed 4 4 | VWAP line, score guide lines |
| `--unwind` | #FF9F43 | Long-unwinding tag |
| `--accent` | #7C6CFF | Buttons, lock and premium states |
| Radius | 8 px chips, 12 px cards, 16 px panels |  |
| Glow | `0 0 24px` of the side colour at 25% | Top-3 cards, active zone, last-price dot |
| Type | Inter Tight 600/700 for names and badges; JetBrains Mono 500 with `tabular-nums` for every number |  |

Light theme: swap surfaces to #F7F8FA / #FFFFFF, text to #0B1220, and darken bull/bear to #0FA968 / #E23A4C for contrast. Theme switch (sun/moon) lives in the sidebar footer.

### App shell

- Collapsible left rail, 64 px collapsed and 220 px open: logo, Home, Board, Journal, Settings; footer with market-status pill ("Market open" green dot), theme switch, user avatar.
- Top bar: "Search stocks" with a Ctrl+K command palette (symbol jump), index strip (NIFTY 50, NIFTY BANK, INDIA VIX with % change), feed-health dot (green live, amber delayed > 5 s, red disconnected).

### Screen: Board (Market X-Ray), desktop ≥ 1600 px

Reference `01-market-xray-desktop.png`. Five vertical zones, left to right, all sharing one horizontal centre line. Bullish fills the top half and Bearish the bottom half.

1. **Pulse strip** (top-left, about 40% of the width, 90 px tall): beeswarm of every stock on its day % change from −4% to +4% (clamp beyond). Labels: lagging sector + %, leading sector + %, big Bullish and Bearish counts at the right. Reference `02-market-pulse-sectors.jpg`.
2. **Sector rail** (120 px): sectors sorted by average % change, each row = name, %, and a segmented breadth bar (one segment per stock, green up, red down).
3. **Strength fan** (Canvas, flexible width): x = time since 09:15, y = score. One 1 px path per stock, opacity 0.35, glow on hover. Faint horizontal guides at scores +1, +2, +3, +5 and the mirrored negatives. Dotted heat-grid background that brightens where paths are dense. All paths start at one origin point on the centre line.
4. **Gate** (90 px): a bracketed column where the paths end. Short Bezier curves link the gate to each card in the columns. Decorative; draw on Canvas under the cards.
5. **Card columns**: four columns per side, cards growing in size towards the right. Column 4 = ranks 1 to 3, column 3 = ranks 4 to 7, column 2 = ranks 8 to 14, column 1 = ranks 15 to 22. Each card = compact board card (below) with its OI tag.
6. **Top-3 detail stack** (about 510 px, far right): three large cards per side. The first is tallest. Contents: avatar, symbol, sector; big BULLISH or BEARISH badge; conviction ring (0 to 100) with dots; mini zone chart with R1, R2, S1 and OI tag; bottom row of Zone, Support, Resistance, R:R and Risk with a range slider from stop to target and a marker at the last price.

Between 1024 and 1599 px drop the fan to 50% width and show two card columns. Below 1024 px use the mobile layout.

### Component: compact board card

Reference `04-board-card-volume-profile.jpg`.

- Top-left label block: symbol (Inter Tight 700), % change in side colour, optional two-letter avatar, five conviction dots.
- Top-right rank badge `01`, plus `▲2` / `▼1` rank change for 50 s after a move; a 1.5 s glow pulse when a stock enters the top 10.
- Body: card volume profile (Engine §8) drawn on Canvas; buy bars from the left in the side colour, sell bars from the right in the opposite colour at 60% opacity.
- Active zone = filled band at `--bull-soft` or `--bear-soft` with a 1 px border; older zones hatched at 45°.
- Last-price pill on the right edge with a dashed line across the card.
- OI tag chip at the bottom (LONG BUILD-UP etc.).
- Hover: highlight this stock's fan path and show a tooltip with score, CONV, VWAP and Z. Click: open the zone chart.

### Component: zone chart (drawer on desktop, bottom sheet on mobile)

References `03a` to `03d`. Width 720 px on desktop.

- Header: avatar, symbol, sector, sparkline; then price and change; then a two-column stat grid: RANK, VWAP, Z/S1 (or Z/R1), R:R on the left; CONV, OB, R1/R2 (or S1/S2), RULE on the right. Stop values in `--level`, targets in the side colour.
- Chart (Lightweight Charts, 360 px tall desktop): 1-minute candles from 09:15; dashed VWAP; every order block of the day as a box spanning only its own lifetime; liquidity lines as short horizontal segments; numbered levels as dashed lines with labels at the left ("S2 111.91"); the current zone box labelled "OB Z 113.20"; a pulsing dot at the last price. Only the current setup carries labels.
- Implement boxes, segments and labels as Lightweight Charts drawing primitives in `web/src/charts/primitives/`.
- Footer: previous and next stock buttons (J and K keys), "Add to journal" which pre-fills a trade.

### Screen: Home

- Market status card (open, pre-open, closed or holiday, with session times), breadth bar (up vs down), index strip.
- Top picks: 3 bullish and 3 bearish rows with symbol, % change, CONV dots and R:R. Hover (desktop) or tap (mobile) opens the zone chart without leaving the page.
- Sector flow panel: top 5 and bottom 5 sectors by average score.

### Mobile layout (< 1024 px)

Reference `05-board-mobile-overview.jpg`. Top to bottom: pulse strip (swipe horizontally), breadth bar, Bullish board as a two-column grid (ranks 1 to 3 large, the rest compact), divider, Bearish board. Tapping a card opens the zone chart in a bottom sheet with next and previous buttons. The board refreshes every minute without moving the scroll position.

### Motion

- Minute refresh: re-rank with a FLIP animation over 400 ms; numbers tick over with a 200 ms tween.
- Fan paths extend by one point per minute, no full redraw.
- Respect `prefers-reduced-motion`: no tweens, no glow pulses.

### Accessibility

Never rely on colour alone: every side colour is paired with a word or an arrow (BULLISH, ▲). Text contrast at least 4.5:1 on its surface. All interactive elements reachable by keyboard.

## Trading journal

The journal needs no live market data: it is a trade table plus analytics, laid out exactly like `06-trading-journal.png`. Trades come in three ways: manual entry, CSV import of the broker's tradebook, and "Add to journal" from a zone chart.

### Data model

```sql
create table trades (
  id uuid primary key default gen_random_uuid(),
  symbol text not null, side text check (side in ('long','short')),
  qty integer not null, entry_price numeric(12,2) not null, exit_price numeric(12,2),
  opened_at timestamptz not null, closed_at timestamptz,          -- From and To dates
  segment text default 'EQ',                                    -- EQ, FUT, OPT
  setup text,                                                   -- Order Block, Breakout, Pullback, Momentum, Reversal, Other
  fees numeric(12,2) default 0, notes text,
  source text default 'manual',                                 -- manual, csv, board
  snapshot jsonb                                                -- board stats at entry when added from a chart
);
create table trade_tags (trade_id uuid references trades on delete cascade, tag text, primary key (trade_id, tag));
-- Default tags: Followed plan, Disciplined, Early exit, Revenge, Late entry, Oversized, FOMO
```

P&L per trade = (exit − entry) × qty for long, (entry − exit) × qty for short, minus fees. Fees come from a `charges` table (rates per segment with an effective-from date) that the operator fills from the broker's published charges; never hard-code rates.

### Metrics (all for the selected range)

| Metric | Definition |
| --- | --- |
| Net P&L | Sum of trade P&L after fees |
| Win rate | Winning trades ÷ closed trades |
| Profit factor | Gross profit ÷ gross loss |
| Expectancy | Net P&L ÷ closed trades |
| Avg win / loss and payoff | Mean winner, mean loser, their ratio |
| Max drawdown | Largest peak-to-trough fall of cumulative P&L, with the trough date |
| Best and worst day | Highest and lowest daily P&L with date |
| Current streak | Consecutive winning or losing trades up to today; best and worst run |
| Long vs short | Trade count and P&L for each side |

### Layout (top to bottom)

1. Range tabs: This month, Last 30 days, This FY (1 April to today), All time; the date range in mono beside them.
2. Net P&L hero with trades, wins and fees; long and short mini-cards on the right; cumulative P&L line (accent violet) with a drawdown line (bear red) under it.
3. KPI strip of 8 tiles: win rate, profit factor, expectancy, avg win/loss, max drawdown, best day, worst day, current streak.
4. Daily P&L heatmap: weekdays as rows, weeks as columns, red to green scale; side panel with trading days, green days, red days, average green and red day.
5. Monthly P&L bars and a wins vs losses donut.
6. P&L by setup and P&L by weekday.
7. Top symbols and Habits & mistakes: horizontal bars per tag with trade count and wins.
8. Trades table: date, symbol with Long/Short chip, qty, entry → exit, P&L, setup, tags, View; filters All/Long/Short, setup dropdown, symbol search; 25 rows per page.

### Import

- CSV import maps the broker tradebook columns (symbol, trade type, quantity, price, time) and pairs fills into round trips first-in, first-out, including partial fills. Look at khata's matcher for the Indian edge cases.
- Re-importing the same file must not create duplicates (hash of order id and fill time).

## Build phases for Claude Code

Nine phases, each ending in checks Claude Code runs and shows before starting the next. Phases 0 to 3 need no broker account because replay mode supplies the data; plug the real broker in at the end of Phase 1.

### Repo layout

```text
flowboard/
  CLAUDE.md                 # commands, conventions, "read docs/SPEC.md first"
  docs/SPEC.md              # this document
  docs/reference/           # reference screenshots
  docker-compose.yml        # db, redis, ingest, engine, api, web, caddy
  .env.example
  backend/
    pyproject.toml          # uv, ruff, mypy --strict, pytest
    app/adapters/{base,kite,upstox,replay}.py
    app/ingest/             # stream, bar builder, tick rule, backfill
    app/engine/             # adm, strength, oi, vwap, sectors, smc_wrap, levels, conviction, profile, compute.py
    app/api/                # routes, ws hub, auth
    app/db/                 # SQLAlchemy models, Alembic migrations
    config/engine.yaml
    data/{sectors.csv, calendar/2026.json, calendar/2027.json}
    tests/{unit,replay,fixtures}
  web/
    src/{app,components,screens,charts/primitives,canvas,stores,api,theme}
    tests/e2e (Playwright)
```

### API contract

| Method | Path | Returns |
| --- | --- | --- |
| GET | `/api/v1/status` | Market state, feed health, last tick, last compute time |
| GET | `/api/v1/board` | Latest BoardSnapshot (Engine section) |
| GET | `/api/v1/paths` | Score per stock per minute since 09:15, for the fan |
| GET | `/api/v1/stocks/{sym}` | Detail stats, levels, all order blocks and liquidity lines of the day |
| GET | `/api/v1/stocks/{sym}/bars?tf=1m` | Today's candles + VWAP series |
| GET/POST/PATCH/DELETE | `/api/v1/trades` | Journal CRUD |
| GET | `/api/v1/journal/stats?from=&to=` | All journal metrics and chart series |
| POST | `/api/v1/journal/import` | Tradebook CSV upload |
| GET | `/api/v1/broker/login`, `/api/v1/broker/callback` | Daily broker OAuth |
| WS | `/ws` | `{type:"snapshot"}` once a minute; `{type:"ltp", sym, ltp, chg}` at most 1 per second per symbol; `{type:"status"}` on change |

### Phases

**Phase 0: scaffold (half a day)**

- [ ] Repo, CLAUDE.md, Docker Compose with Postgres + TimescaleDB, Redis, empty api and web; GitHub Actions running lint, type-check and tests.
- [ ] Check: `docker compose up` serves `/api/v1/status` and a blank web shell; CI green.

**Phase 1: data layer**

- [ ] Adapter interface, replay adapter, tick recorder, bar builder with tick-rule volume split, OI per minute, Redis and Postgres writes, history backfill, calendar, sector map.
- [ ] Kite adapter with daily OAuth; Upstox adapter after it.
- [ ] Check: replaying a recorded session produces bars identical to the broker's own 1-minute bars within 0.05% on close and 1% on volume for 20 sampled symbols.

**Phase 2: engine**

- [ ] Every function in the Analytics engine section, each with unit tests; `compute()` pure and deterministic.
- [ ] Golden tests: the two R:R examples (2.7 and 2.8); OI tag truth table; a choppy stock scores 0; a split day is excluded from ADM.
- [ ] Check: a full compute for 220 symbols takes under 3 s on the target server (print timing).

**Phase 3: API and realtime**

- [ ] All endpoints above, Pydantic models, WebSocket hub, admin login.
- [ ] Check: during replay at 10×, a test client receives one snapshot per simulated minute with no gaps.

**Phase 4: front-end foundation**

- [ ] Tokens, both themes, app shell, command palette, WebSocket store, compact board card, Home screen.
- [ ] Check: Home renders live from replay; Playwright screenshot at 1440 px reviewed against the reference.

**Phase 5: Market X-Ray**

- [ ] Pulse strip, sector rail, strength fan (Canvas), gate curves, four card columns per side, top-3 detail stack, FLIP re-rank.
- [ ] Check: 60 fps while hovering with 220 paths (Chrome performance panel); side-by-side screenshot with `01-market-xray-desktop.png`.

**Phase 6: zone chart**

- [ ] Lightweight Charts with primitives for zone boxes, liquidity segments, numbered levels and last-price dot; stats header; drawer and bottom sheet; J and K navigation.
- [ ] Check: for a replayed stock, every level printed in the header appears on the chart at the same price.

**Phase 7: journal**

- [ ] Tables, CRUD, CSV import with round-trip matching, metrics, all charts and the trades table.
- [ ] Check: metrics match a hand-calculated spreadsheet of 30 sample trades to the rupee.

**Phase 8: mobile and polish**

- [ ] Mobile layout, reduced motion, keyboard access, empty and error states (no token, feed down, holiday).
- [ ] Check: Playwright run at 390 × 844 and 1920 × 1080 with no layout overflow.

**Phase 9: production**

- [ ] Everything in the Deployment plan section.
- [ ] Check: one full live session (09:15 to 15:30) with no missed minute and a feed-loss drill passed.

### Prompts to paste into Claude Code

1. "Read docs/SPEC.md and the images in docs/reference. Then build Phase 0 only. Run its check and show me the output."
2. For each later phase: "Build Phase N from docs/SPEC.md. Write tests first for anything in the Analytics engine. Stop when Phase N's check passes and summarise what changed."
3. For UI phases: "Take a Playwright screenshot at 1920×1080 and compare it with docs/reference/\<file>. List the visible differences and fix them."

## Deployment plan

Run everything with Docker Compose on one always-on Linux server in India, reachable only over a private network, deployed from GitHub Actions, and frozen during market hours. Two environments are enough: local (replay data) and production (live broker).

### Server

- A cloud VM in a Mumbai region or a machine on your office network. Start with 2 vCPU, 4 GB RAM and 40 GB SSD running Ubuntu 24.04 LTS; resize after Phase 2's timing check if one compute takes more than 3 s.
- Clock: chrony with an Indian NTP pool; set the server timezone to UTC and do all market logic in `Asia/Kolkata` in code.
- Storage estimate: about 220 symbols × 375 one-minute bars a day × about 250 sessions is roughly 21 million bars a year, small for TimescaleDB with compression on.

### Network and access

- Install Tailscale on the server and on every device that should see the app (or put Cloudflare Access in front). Do not open ports 80 and 443 to the internet.
- Caddy terminates HTTPS on the Tailscale hostname and proxies `/api` and `/ws` to the API container and everything else to the static web build.
- Firewall (ufw): deny all inbound except SSH and HTTPS on the Tailscale interface.
- The broker OAuth redirect URL points at the Tailscale hostname, so the morning login works from your phone on the tailnet.

### Secrets

`.env` on the server, mode 600, never committed: `BROKER=kite`, `KITE_API_KEY`, `KITE_API_SECRET`, `FERNET_KEY` (encrypts the stored access token), `POSTGRES_PASSWORD`, `ADMIN_PASSWORD_HASH`, `ALERT_TELEGRAM_TOKEN`, `ALERT_CHAT_ID`. The repo ships `.env.example` only.

### CI/CD (GitHub Actions)

1. On every pull request: ruff, mypy, pytest (unit and replay), web type-check, Vitest, Playwright smoke at two viewports.
2. On a version tag: build `api`, `ingest`, `engine` (one Python image with three commands) and `web`; push to GitHub Container Registry.
3. Deploy job over SSH (through Tailscale): `docker compose pull`, run Alembic migrations, `docker compose up -d`, then poll `/api/v1/status` until healthy; roll back to the previous tag if it fails.
4. Deploy freeze: the job refuses to run between 09:00 and 15:45 IST on trading days, reading the same calendar file the app uses.

### Daily schedule (IST, trading days)

| Time | Job |
| --- | --- |
| 08:30 | Refresh instrument master, build universe, roll futures on expiry |
| 08:40 | Fetch 60 days of daily bars; compute ADM candidates |
| 08:45 | Alert if no valid broker token: "Tap to connect broker" link |
| 09:15 | Open the stream; first snapshot at 09:16:02 |
| Every minute | Bars close at :00, engine runs at :02, snapshot pushed by :04 |
| 15:30 | Close the stream after the last bar |
| 15:45 | Persist the closing board; compress yesterday's bars |
| 16:00 | Database backup |

### Monitoring and alerts

- `/api/v1/status` reports last tick time, last compute time, subscribed token count and reconnects today.
- The engine writes a heartbeat to Redis every minute. A watchdog in the API sends a Telegram alert if, during market hours, the heartbeat is older than 90 s, the feed reconnects more than 5 times in 10 minutes, or fewer than 95% of tokens ticked in the last 2 minutes.
- Uptime Kuma on a second small machine or free tier pings `/api/v1/status` from outside the server.
- Logs: JSON to stdout, Docker log rotation at 50 MB × 5 files.

### Backups and retention

- Nightly `pg_dump` encrypted with restic to S3-compatible storage; keep 14 daily and 8 weekly. The journal is the irreplaceable data.
- Test a full restore onto a fresh VM once a quarter.
- Minute bars: compress after 7 days, keep 2 years. Raw tick recordings: keep 30 days, plus a few hand-picked sessions as test fixtures.

### Runbook

| Symptom | Action |
| --- | --- |
| 08:45 alert: no broker token | Open Settings → Connect broker from the phone, finish OAuth |
| Feed reconnect storm | Check broker status page; `docker compose restart ingest`; the board backfills the gap from 1-minute history |
| Board frozen, feed healthy | `docker compose logs engine`; restart engine; it recomputes from bars in Redis |
| Wrong holiday behaviour | Fix `data/calendar/<year>.json`, redeploy after 15:45 |
| Server reboot | Compose services use `restart: unless-stopped`; check status page |

## Testing and verification

The recorded-session replay is the backbone of testing: record one full live session in Phase 1, then every later test replays it.

| Layer | Tool | What must pass |
| --- | --- | --- |
| Engine unit | pytest + hypothesis | ADM outlier rule; strength one-sided rule and sign; OI truth table; swing, order-block and mitigation cases on hand-made bars; R:R examples 2.7 and 2.8; conviction weights sum to 1 |
| Bar builder | pytest with recorded ticks | Bars match broker 1-minute history within 0.05% close and 1% volume |
| Replay end-to-end | pytest + replay adapter at 60× | 375 snapshots for a full session, none missing, each within 3 s of compute budget |
| API | pytest + httpx, WebSocket test client | Schemas validate; snapshot order; reconnect resumes |
| Front end unit | Vitest | Number formatting (Indian grouping, 2 decimals), rank-change logic, journal metrics against a fixture |
| Visual | Playwright screenshots at 390, 1440, 1920 px, both themes | No overflow; reviewed side by side with `docs/reference/` |
| Performance | Chrome performance panel | Fan hover at 60 fps with 220 paths; minute update under 100 ms main-thread time |
| Live shadow day | Manual | Before relying on it, run one full session and spot-check 10 stocks' VWAP, day high/low and OI against the broker's own terminal |

## Risks and open decisions

The biggest risk is not technical: the moment anyone outside your own use sees live broker data in this app, it becomes data redistribution, which needs an exchange licence.

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Showing broker API data to other people or selling access | Breach of broker terms; NSE vendor fees apply (from April 2025: ₹24 lakh a year fixed for Level 1 plus per-user fees, or ₹11.5 lakh a year or 10% of revenue for a paid mobile app, per [NSE tariff](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Real_Time_Tariff_Domestic_01042025_.pdf)) | Internal use only; private network; single admin. Get legal advice and an NSE or licensed-vendor feed before any wider use |
| Labels read as investment advice | SEBI research-analyst rules if shared for a fee | Keep labels descriptive (PICK means top score, not buy); disclaimer footer; no sharing. Not legal advice |
| Reference product's terms | Their terms bar bots, scraping and redistributing their data | Never automate or scrape the reference app; build only from the operator's own screenshots and our own maths |
| Copying the reference's identity | IP complaint | Own name, logo and copy; no copied assets or code |
| Daily token expiry | Board stays empty if nobody logs in | 08:45 alert with a one-tap login link |
| Feed gaps or broker outages | Missing minutes, wrong scores | Backfill from 1-minute history on reconnect; health alerts |
| Formula guesswork (conviction, zone, levels) | Numbers differ from the reference | Documented as our own; all thresholds in `engine.yaml`; review after two weeks of live use |
| Unadjusted corporate actions | Inflated scores for weeks | 4× median outlier rule on ADM; manual override table |

### Decisions needed before Phase 1

- [ ] Broker: Zerodha (₹500/month, recommended) or Upstox (free; confirm Plus-plan requirement for the V3 feed).
- [ ] Hosting: Mumbai cloud VM or an office server.
- [ ] Access: only you, or a few named teammates on the tailnet (each with their own login; still internal).
- [ ] Product name and logo.

## Sources

As of 4 Dec 2026. Reference product: the operator's own screenshots plus order-block.com public pages (home, disclosures, terms, updates), read in a browser.

- [Zerodha: Kite Connect plans and data](https://support.zerodha.com/category/trading-and-markets/general-kite/kite-api/articles/historical-data-and-live-market-data-payment-plan)
- [Zerodha: Kite Connect FAQ (redistribution)](https://support.zerodha.com/category/trading-and-markets/general-kite/kite-api/articles/kite-connect-api-faqs)
- [Kite Connect WebSocket docs](https://kite.trade/docs/connect/v3/websocket/)
- [Kite forum: OI in full-mode ticks](https://kite.trade/forum/discussion/6839/open-interest-oi-data-missing)
- [Upstox trading API](https://upstox.com/trading-api/)
- [Upstox Market Data Feed V3](https://upstox.com/developer/api-documentation/v3/get-market-data-feed)
- [Upstox market information APIs (OI)](https://upstox.com/developer/api-documentation/market-information/)
- [NSE real-time data subscription](https://nseindia.com/market-data/real-time-data-subscription)
- [NSE real-time tariff, domestic, from 1 April 2025](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Real_Time_Tariff_Domestic_01042025_.pdf)
- [smart-money-concepts](https://github.com/joshyattridge/smart-money-concepts) · [pyvsmc](https://pypi.org/project/pyvsmc/) · [Lightweight Charts plugins](https://tradingview.github.io/lightweight-charts/docs/plugins/intro) · [OpenAlgo](https://github.com/marketcalls/openalgo) · [LuxAlgo trade-journal](https://trendshift.io/repositories/250053) · [khata](https://github.com/khata-dev/khata) · [TradeNote](https://github.com/Eleven-Trading/TradeNote)
