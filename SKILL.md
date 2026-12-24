---
name: ai-infra-monitor
description: Daily update of yc's bilingual (EN/中文) AI Infra Monitor phone dashboard on GitHub Pages: nine AI-infrastructure sectors (demand, chips, memory, network, power, grid, data centers, cooling, space power), their companies, Boom Scores, a flowchart, a US/world map, trend charts and a dated archive. Use for the daily publish run, a missed day, or changing the app.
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
- `tools/update.sh` build, check, commit, push. `tools/check_page.js` jsdom smoke test (needs `npm i jsdom@24` in /home/claude/jt; skipped if absent).
- `site.json` URL prefix `/ai-infra-monitor/`.

## Daily publish (the helper's steps)
A scheduled check posts "PUBLISH-NEEDED ai-infra-monitor: <date>" to the main chat, which starts a helper thread. Scheduled runs cannot push.

0. `add_repo` yct4792-cpu/ai-infra-monitor with push access; `git clone https://github.com/yct4792-cpu/ai-infra-monitor /home/claude/ai-infra-monitor` (or `git pull` if it exists). If `editions/<date>.json` exists, stop: nothing to do.
1. Copy the newest edition to `editions/<date>.json` and set `id`, `date`, `edition` (e.g. `Friday 25 December 2026` / `2026年12月25日（周五）`).
2. Research the last 24 hours (72 after a weekend), following the master prompt steps A-F: demand (capex, RPO, lab funding), each sector's news, bottlenecks, new campuses or power deals for the map, dated 2026 returns, and what changed. Use WebSearch, then WebFetch the article: never use a snippet as a source. Prices: only from a dated article or quote page (stooq is blocked from this machine).
3. Edit only what changed: replace stale news (keep about 12-20 items, newest first per sector, each with src/url/date), update company `fact`/`ytd` with their sources, add a company when the news shows it belongs (include `sector`, `role`, `stance`, `score`, en+zh).
4. Re-score (Claude's view): Boom Score 0-100 = growth 30% + demand link 25% + momentum 20% + bottleneck power 15% + balance sheet 10%. Stance: Leader, Growing, Potential boom, Watch, Risk. Sector momentum 0-100 and trend Heating / Steady / Cooling. Move a score by more than 10 only with a news reason, and say it in `changes`.
5. Write `headline`, `summary`, `kpis` (4, each sourced), `changes` (what moved vs yesterday), `watch`, `open_questions`, and refresh `sources` (every source used). Every text field is `{"en": "...", "zh": "..."}` in Simplified Chinese with full-width punctuation; keep tickers and company names in English.
6. `bash /home/claude/ai-infra-monitor/tools/update.sh /home/claude/ai-infra-monitor/editions/<date>.json push` → prints `built ...` then `published <date>`. A VALIDATION FAILED message lists what to fix; push nothing until it passes.
7. Check Pages: `gh api "repos/yct4792-cpu/ai-infra-monitor/actions/runs?per_page=3"`; the newest `pages build and deployment` run should end `success` (poll every 15 s, about a minute).
8. On any failure push nothing and report which step failed. Post to yc only on failure.

## Edition schema (keys used by the page)
id, date, edition{en,zh}, headline{}, summary{}, disclaimer{}, kpis[{label{},value,note{},src,url,date}],
sectors[{id,name{},momentum,trend,view:true,summary{},drivers[{}],risks[{}],bottleneck{}}] (ids: demand, compute, memory, network, power, grid, datacenter, cooling, space),
companies[{t,name,sector,role{},stance,score,fact{},fact_view(bool),src,url,date, ytd(number|absent), ytd_src{src,url,date}, q{y,g}}] — q = quote symbols for the Yahoo Finance and Google Finance buttons in the company pop-up: y is the Yahoo symbol (NVDA, 000660.KS, ENR.DE, SU.PA), g is Google's SYMBOL:EXCHANGE (NVDA:NASDAQ, GEV:NYSE, 000660:KRX, ENR:ETR, SU:EPA). Required for every listed company (build fails without it); private companies have "(private)" in name and no q. Check the exchange when adding a company. Both sites refuse to show inside an iframe, so the buttons open the browser.
news[{sector,date,title{},body{},src,url}], map[{name,owner,lat,lon,mw_now,mw_plan,year,type(campus|power|space|hub),note{},src,url,date,loc_approx,lp(label side: null|l|b|t)}],
charts.capex[{label,value,range,note{},src,url,date}], changes[{}], watch[{}], open_questions[{}], sources[{name,url,date}].

## Rules (yc's)
- Bottom tab bar and bottom-right corner stay clear of overlays; the template has the padding script from /mnt/project-files/skills/phone-web-app-rules/SKILL.md. Keep it, keep tabs at the bottom, never let content show below the bar. Tab label text stays small (span.lb) and icons have their own class (span.ic).
- Light view is the default (yc, 24 Dec 2026: the dark view doesn't suit them). A 🌙/☀️ button at the top right, beside EN/中文, switches to dark and is remembered (localStorage `aiinfra-theme`; the head script sets `data-th` on <html> before paint). Colours live in CSS variables (`:root` dark, `:root[data-th=light]` light) and, for SVG, in the JS palette `PAL.light`/`PAL.dark` (`P.*`) and `HEX`/`HEXL` via `getC()`. Any new colour must be added for both themes; never hard-code a colour in an SVG string.
- Facts carry source and date; scores, stances, trends and "watch" are labelled Claude's view. Research, not advice.
- No links copied from emails; sources are the article pages actually opened.

## Lessons (24 Dec 2026)
- First edition built from sources dated Nov-Dec 2026. Many latest 2026 returns (Vertiv, optics, grid names) had no dated December source; they show "—" until one is found.
- Nvidia fell about 32% in 2026 (CEO exit 12 Nov, return 23 Nov, board probe); power stocks fell then rebounded in December; neoclouds hit a financing crunch. Check these storylines each day.
- No headless browser; verify with build.py's summary and check_page.js (jsdom). Map/flowchart SVGs can be rendered to PNG with cairosvg for a visual check (Chinese glyphs won't render there; they do on phones).
