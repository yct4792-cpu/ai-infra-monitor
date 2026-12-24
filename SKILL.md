---
name: ai-infra-monitor
description: Weekly (Sunday 2 AM Malaysia time) update of yc's bilingual (EN/中文) AI Infra Monitor phone dashboard on GitHub Pages: 14 sectors of the AI value chain, upstream to downstream (materials, power, space power, chip equipment, grid, chips, memory, network, data centers, cooling, clouds and model labs, agentic AI, AI devices, robotics), their companies, Boom Scores, a flowchart, a US/world map, trend charts and a dated archive. Includes an Intel-style weekly brief per company. Use for the weekly publish run, a missed week, or changing the app.
---

# AI Infra Monitor

- Live site: https://yct4792-cpu.github.io/ai-infra-monitor/ (GitHub Pages, branch `main`; the build writes `docs/` and mirrors it to the repo root, so Pages works from `/` or `/docs`).
- Master copy: repo `yct4792-cpu/ai-infra-monitor`. The cloud machine is wiped each run, so clone it first.
- The full research prompt and scoring rules live in yc's Claude Doc "AI infrastructure daily monitor: master prompt" (https://claude.ai/artifact/Ck4ZFqDe3hkqQTQoUrCAgB). This file repeats what a run needs.

## Layout
- `editions/YYYY-MM-DD.json` one file per day (the source of truth; schema below). Never edit old editions except to fix an error.
- `tools/build.py` validates the newest edition (every text en+zh, every fact sourced unless `fact_view`, every ytd sourced, every news item has a url) and builds `docs/index.html` (data inlined), `docs/data/history.json` (sector momentum and company scores per date), `docs/data/editions/`, sw.js, manifest, icons; then mirrors to the root.
- `tools/template.html` the page (6 bottom tabs: Today, Chain, Sectors, Boom, Map, History; EN/中文 at top right).
- `tools/maps.json` world and US land paths (from world-atlas / us-atlas, equirectangular; US x scaled by cos 38°). World: x=(lon+180)*2, y=(84-lat)*2. US: x=(lon+125)*0.788*20, y=(50-lat)*20.
- `tools/update.sh` build, check, commit, push (one edition). `tools/weekly.sh` files validated briefs from briefs/incoming, then runs update.sh. `tools/validate_co.py` checks a brief (copied from Intel Daily, ticker list = newest edition). `briefs/BRIEF_SCHEMA.md` the brief format. `tools/check_page.js` jsdom smoke test (needs `npm i jsdom@24` in /home/claude/jt; skipped if absent).
- Yahoo Finance / Google Finance buttons in every listed company's pop-up (from `q`); both sites refuse iframes, so they open the browser.
- `site.json` URL prefix `/ai-infra-monitor/`.

## Weekly publish (the helper's steps) — every Sunday 2:00 AM Malaysia time
yc (24 Dec 2026): "No need daily update, you can go for weekly update at every Sunday morning 2am, and I read it at Sunday." A scheduled check posts "PUBLISH-NEEDED ai-infra-monitor-weekly: <date>" to the main chat, which starts a helper thread. Scheduled runs cannot push.

- **Edition id** = the Sunday run date (MYT), `editions/<date>.json`. **week_of** for briefs = the Monday of the week just ended (Sun 27 Dec 2026 → `2026-12-21`).
- **Published when** `editions/<date>.json` exists on main. If it does, stop: nothing to do.
- **Usage guide:** about 3.3-3.6M tokens for the 58 briefs (about 60k each, as in Intel Daily's weekly run) plus about 0.3-0.5M for the dashboard refresh of 14 sectors and 83 companies.

0. `add_repo` yct4792-cpu/ai-infra-monitor with push access; `git clone https://github.com/yct4792-cpu/ai-infra-monitor /home/claude/ai-infra-monitor` (or `git -C /home/claude/ai-infra-monitor pull` if it exists).
1. **Dashboard refresh (the whole week, not one day):** copy the newest edition to `editions/<date>.json`; set `id`, `date`, `edition` (e.g. `Sunday 27 December 2026 · weekly` / `2026年12月27日（周日）· 周报`). Follow the master prompt steps A-F for the past 7 days: demand, every sector's news, bottlenecks, map (new campuses or power deals), dated returns, what changed. WebSearch, then WebFetch the article; never cite a snippet. Prices only from a dated article or quote page (stooq is blocked from this machine). Keep 12-20 `news` items, newest first, each with src/url/date. Re-score every company and sector (Boom Score = growth 30% + demand link 25% + momentum 20% + bottleneck power 15% + balance sheet 10%; stance Leader/Growing/Potential boom/Watch/Risk; sector momentum 0-100, trend Heating/Steady/Cooling); move a score by more than 10 only with a news reason. Write `headline`, `summary`, 4 sourced `kpis`, `changes` (what moved this week), `watch`, `open_questions`, `sources`. Every text is `{"en","zh"}` (Simplified Chinese, full-width punctuation). Keep every listed company's `q` (Yahoo/Google symbols).
2. **Company briefs (58 companies):** every listed company in the edition EXCEPT the 20 that link to Intel Daily (NVDA AMD GOOGL SPCX MSFT AVGO META ORCL MRVL CRWV AMZN TSM ASML SNDK MU ARM TSLA SNOW QCOM INTC). The private companies (names end "(private)": TerraPower, Starcloud, Cowboy Space, Figure, Unitree) get no brief; their news goes in the sector news. Today's list: 000660.KS 005930.KS WDC ANET LITE COHR AAOI CIEN CRDO ALAB GEV CEG VST TLN NRG BE OKLO ETN PWR ENR.DE SU.PA CMI POWI DELL NBIS IREN EQIX DLR SMCI VRT MOD NVT TT JCI RKLB PL RDW FCX MP CCJ AMAT LRCX KLAC 8035.T AMKR PLTR CRM NOW PATH AAPL EL.PA 1810.HK 9880.HK TER 6954.T 6324.T HSAI SYM (recompute it if companies were added or removed).
   For each, research the week and write `briefs/incoming/<TICKER>.json` exactly per `briefs/BRIEF_SCHEMA.md` (same format as Intel Daily's briefs: price, week %, YTD, headline, tldr, short/long-term view, 6-10 news items covering CEO, Customers, Rivals and Hot news where there is any, each with 2-5 own-words points, analysts with 3-6 named calls and Claude's view, fundamentals, products, catalysts, and the full `zh` block). Non-US prices in local currency are fine; say which in `price_date` (e.g. "26 Dec 2026, KRW"). Split into about 9-10 parallel helpers of 6 companies (tell them not to post to anyone and to write only their own files). Check each: `python3 -I /home/claude/ai-infra-monitor/tools/validate_co.py /home/claude/ai-infra-monitor/briefs/incoming/<TICKER>.json` → `OK`.
3. **Publish:** `bash /home/claude/ai-infra-monitor/tools/weekly.sh /home/claude/ai-infra-monitor/editions/<date>.json push` → prints `briefs filed: N, failed ...`, `built ...`, `published <date>`, then the success line `weekly published <date>: N briefs`. Briefs that fail validation stay in briefs/incoming (git-ignored) and are listed; fix and rerun, or report them. A VALIDATION FAILED from build.py means the edition needs fixing; nothing is pushed.
4. **Check Pages:** `gh api "repos/yct4792-cpu/ai-infra-monitor/actions/runs?per_page=1"` — the newest `pages build and deployment` run should end `success` (poll every 15 s, about a minute).
5. On any failure push nothing and report which step failed.

Briefs live in `briefs/<TICKER>/<week_of>.json`; build.py copies each company's newest one to `docs/data/briefs/<TICKER>.json`, and the company pop-up shows a "Read this week's brief" button that opens it in the app. The 20 Intel Daily companies show "Full weekly brief in Intel Daily", which opens that page inside the app (iframe) with an open-in-browser link.

## Edition schema (keys used by the page)
id, date, edition{en,zh}, headline{}, summary{}, disclaimer{}, kpis[{label{},value,note{},src,url,date}],
sectors[{id,name{},momentum,trend,view:true,summary{},drivers[{}],risks[{}],bottleneck{}}] (ids, in chain order: materials, power, space, equipment, grid, compute, memory, network, datacenter, cooling, demand, agents, devices, robotics; the Chain tab groups them into 6 layers in tools/template.html rChain),
companies[{t,name,sector,role{},stance,score,fact{},fact_view(bool),src,url,date, ytd(number|absent), ytd_src{src,url,date}, q{y,g}}] — q = quote symbols for the Yahoo Finance and Google Finance buttons in the company pop-up: y is the Yahoo symbol (NVDA, 000660.KS, ENR.DE, SU.PA), g is Google's SYMBOL:EXCHANGE (NVDA:NASDAQ, GEV:NYSE, 000660:KRX, ENR:ETR, SU:EPA). Required for every listed company (build fails without it); private companies have "(private)" in name and no q. Check the exchange when adding a company. Both sites refuse to show inside an iframe, so the buttons open the browser.
news[{sector,date,title{},body{},src,url}], map[{name,owner,lat,lon,mw_now,mw_plan,year,type(campus|power|space|hub),note{},src,url,date,loc_approx,lp(label side: null|l|b|t)}],
charts.capex[{label,value,range,note{},src,url,date}], changes[{}], watch[{}], open_questions[{}], sources[{name,url,date}].

## Rules (yc's)
- Bottom tab bar and bottom-right corner stay clear of overlays; the template has the padding script from /mnt/project-files/skills/phone-web-app-rules/SKILL.md. Keep it, keep tabs at the bottom, never let content show below the bar. Tab label text stays small (span.lb) and icons have their own class (span.ic).
- Light view is the default (yc, 24 Dec 2026: the dark view doesn't suit them). A 🌙/☀️ button at the top right, beside EN/中文, switches to dark and is remembered (localStorage `aiinfra-theme`; the head script sets `data-th` on <html> before paint). Colours live in CSS variables (`:root` dark, `:root[data-th=light]` light) and, for SVG, in the JS palette `PAL.light`/`PAL.dark` (`P.*`) and `HEX`/`HEXL` via `getC()`. Any new colour must be added for both themes; never hard-code a colour in an SVG string.
- Facts carry source and date; scores, stances, trends and "watch" are labelled Claude's view. Research, not advice.
- No links copied from emails; sources are the article pages actually opened.

## Map
- Three views: USA (states, us-atlas), Asia (land-50m clipped with shapely to lon 95-150, lat -12..46, shown from lon 100) and World (land-110m). Points are numbered on the map (no text labels, they collided) and the list below uses the same numbers. Types: campus, power, fab, materials, robotics, space, hub (circles for campus/power/space/hub sized by MW; squares fabs, diamonds materials, rounded squares robotics). `lp` (l or b) moves a number badge left or below when points crowd. Background-only locations say so in their note and have no src.

## Lessons (24 Dec 2026)
- First edition built from sources dated Nov-Dec 2026. Many latest 2026 returns (Vertiv, optics, grid names) had no dated December source; they show "—" until one is found.
- Nvidia fell about 32% in 2026 (CEO exit 12 Nov, return 23 Nov, board probe); power stocks fell then rebounded in December; neoclouds hit a financing crunch. Check these storylines each day.
- No headless browser; verify with build.py's summary and check_page.js (jsdom). Map/flowchart SVGs can be rendered to PNG with cairosvg for a visual check (Chinese glyphs won't render there; they do on phones).
