---
name: ai-infra-monitor
description: Weekly (Sunday 2 AM Malaysia time) update of yc's bilingual (EN/中文) AI Infra Monitor phone dashboard on GitHub Pages: 14 sectors of the AI value chain, upstream to downstream (materials, power, space power, chip equipment, grid, chips, memory, network, data centers, cooling, clouds and model labs, agentic AI, AI devices, robotics), their companies, Boom Scores, a flowchart, a US/world map, trend charts and a dated archive. Includes an Intel-style weekly brief per company (full for the week's 10-15 key movers, short for the rest), fed by a free GitHub Actions data job. Use for the weekly publish run, a missed week, or changing the app.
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
- `tools/fetch_market.py` + `.github/workflows/market-data.yml` the free Saturday data job (Yahoo chart API, Google News RSS, Yahoo search; tested from GitHub Actions 24 Dec 2026; SEC needs a contact User-Agent and Nasdaq's API timed out, so neither is used). `tools/apply_market.py` copies its prices into an edition.
- `tools/update.sh` build, check, commit, push (one edition). `tools/weekly.sh` files validated briefs from briefs/incoming, then runs update.sh. `tools/validate_co.py` checks a brief (copied from Intel Daily, ticker list = newest edition). `briefs/BRIEF_SCHEMA.md` the brief format. `tools/check_page.js` jsdom smoke test (needs `npm i jsdom@24` in /home/claude/jt; skipped if absent).
- Yahoo Finance / Google Finance buttons in every listed company's pop-up (from `q`); both sites refuse iframes, so they open the browser.
- `site.json` URL prefix `/ai-infra-monitor/`.

## Weekly publish (the helper's steps) — every Sunday 2:00 AM Malaysia time, low-token setup
yc (24 Dec 2026): weekly only, "every Sunday morning 2am". Then (24 Dec): "Yes, switch it" to the cheaper setup below. A scheduled check posts "PUBLISH-NEEDED ai-infra-monitor-weekly: <date>" to the main chat, which starts a helper thread. Scheduled runs cannot push.

How it saves tokens: a free GitHub Actions job (`.github/workflows/market-data.yml`, Saturday 14:00 UTC = 10 PM MYT) runs `tools/fetch_market.py` and commits `market/latest.json` (+ `market/<date>.json`): for every listed company the last close, week %, 2026 YTD % (vs the last close of 2025), 52-week range, currency, and up to 10 headlines of the past 7 days (Google News RSS + Yahoo Finance search) with links, plus `rank` (companies ordered by attention = |week %| + 0.4 × headline count). No Claude tokens. Prices and returns then go into the edition mechanically (`tools/apply_market.py`, run by weekly.sh). Claude only writes the words.

- **Edition id** = the Sunday run date (MYT), `editions/<date>.json`. **week_of** for briefs = the Monday of the week just ended (Sun 27 Dec 2026 → `2026-12-21`).
- **Published when** `editions/<date>.json` exists on main. If it does, stop.
- **Usage guide:** about 0.8-1.0M tokens a Sunday (12 full briefs × ~30k, ~46 short updates × ~5k, dashboard ~0.2-0.3M). The fallback week (no market file) costs more, about 1.5-2M.

0. `add_repo` yct4792-cpu/ai-infra-monitor with push access; `git clone https://github.com/yct4792-cpu/ai-infra-monitor /home/claude/ai-infra-monitor` (or `git -C /home/claude/ai-infra-monitor pull`).
1. **Check the market file:** `python3 -c "import json;m=json.load(open('/home/claude/ai-infra-monitor/market/latest.json'));print(m['date'],m['prices_ok'],'/',m['listed'])"`. Good = dated yesterday (Saturday) or today, and prices_ok at least 80% of listed. If it is missing or stale, try once `gh api -X POST repos/yct4792-cpu/ai-infra-monitor/actions/workflows/market-data.yml/dispatches -f ref=main`, wait 5 minutes, `git pull`, check again. If still not good: **fallback** = no market file; get each company's price and week move from web search for the full-brief companies only, leave other companies' prices as they were, and say "fallback week" in `changes`.
2. **Dashboard refresh:** copy the newest edition to `editions/<date>.json`; set `id`, `date`, `edition` (e.g. `Sunday 27 December 2026 · weekly` / `2026年12月27日（周日）· 周报`). Read the market file's headlines sector by sector; open an article only for the few stories that change a sector's picture (WebFetch the headline's url; never cite a headline alone as a fact, cite the article). Refresh `news` (12-20 items, newest first, src/url/date), sector summaries, drivers, risks, momentum and trend, company facts that changed, scores and stances (Boom Score = growth 30% + demand link 25% + momentum 20% + bottleneck power 15% + balance sheet 10%; move a score by more than 10 only with a news reason), `headline`, `summary`, 4 sourced `kpis`, `changes`, `watch`, `sources`. Do NOT type prices or YTD: apply_market.py fills `ytd`, `week`, `price` from the market file. Every text is `{"en","zh"}`.
3. **Pick the tiers:** full briefs for the 10-15 companies that matter most this week: start from `rank` in the market file (big weekly moves, many headlines), add any company with earnings, a guidance change, a big contract or a CEO/legal event, and skip the 20 that link to Intel Daily (NVDA AMD GOOGL SPCX MSFT AVGO META ORCL MRVL CRWV AMZN TSM ASML SNDK MU ARM TSLA SNOW QCOM INTC) and the private ones (names end "(private)"). Every other listed company gets a **short update**.
4. **Write the briefs** to `briefs/incoming/<TICKER>.json` (see `briefs/BRIEF_SCHEMA.md`):
   - **Full** (`"depth": "full"` or no depth): the full Intel-style schema. Use the market file for price, week %, YTD, 52-week range and the headlines; open 3-5 of its articles for facts, analyst calls and fundamentals. About 30k tokens each.
   - **Short** (`"depth": "short"`): only ticker, week_of, depth, price, price_date, week_change_pct, ytd_pct (all from the market file), headline, tldr (2-3 sentences), short_term and long_term {view,text}, news (1-4 items made from the market file's headlines: tag, tone, title, text, source, url; no extra searching), sources, and zh {headline, tldr, short_term_text, long_term_text, news[{tag,title,text}]}. About 4-6k tokens each. If a company had no headlines this week, say so in tldr and keep last week's view.
   Split full briefs across 3-4 helpers and short updates across 2-3 helpers (tell them to write only their own files and not to post anywhere). Check each: `python3 -I /home/claude/ai-infra-monitor/tools/validate_co.py /home/claude/ai-infra-monitor/briefs/incoming/<TICKER>.json` → `OK`.
5. **Publish:** `bash /home/claude/ai-infra-monitor/tools/weekly.sh /home/claude/ai-infra-monitor/editions/<date>.json push` → prints `briefs filed: N, failed ...`, `applied market data <date> to N companies`, `built ...`, `published <date>`, then the success line `weekly published <date>: N briefs`. Briefs that fail validation stay in briefs/incoming (git-ignored) and are listed; fix and rerun. A VALIDATION FAILED from build.py means the edition needs fixing; nothing is pushed.
6. **Check Pages:** `gh api "repos/yct4792-cpu/ai-infra-monitor/actions/runs?per_page=3"` — the newest `pages build and deployment` run should end `success` (poll every 15 s, about a minute). Then post one short "AI Infra Monitor weekly update done" line in the main chat (yc's choice).
7. On any failure push nothing and report which step failed.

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
