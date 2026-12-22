# Korean Stock Screener — Public V1.0

User-approved public UI release: 2026-12-18. https://ykvic1.github.io/screener/ . The legacy public repository URL redirects to this live public site; morning health checks the canonical page directly. The default page and short-term URL connect directly to the existing personal Pages; no changes to personal collection, scoring, or 08:00 operations. The page remains noindex to avoid unsolicited search-engine promotion during initial acceptance.

## Operation

The default mode and `?view=connected` read already-served personal Pages operational scores, rank history and market snapshots, verify model, date, roster overlap and rank-history digest, then render derived ranks and the existing short-term formula in the browser. No new data file is committed, uploaded or copied to this repository. Refresh on entry, visibility return and every 30 minutes while visible; on failure keep the last validated result in the open tab, never substitute demo data. The separate read-only health job reads the live public page and records only its access status, whether rankings match the previous KRX session, and whether a successful observation was made before 08:00 KST. The embedded short-term calculation is a copy of the personal source at development time; future algorithm changes require synchronization. Raw provider values are not displayed in the public UI; source market data is fetched into browser memory to calculate the filter and derived reference prices. The page is public, not access-controlled. The synthetic test page remains explicitly available at `?view=demo`.

## Source review (2026-12-18; not an approval)

The FSC listing and stock-quote catalog pages now identify KOGL Type 1 alongside third-party attribution/share-alike conditions. KOGL Type 1 expressly allows commercial and noncommercial use and modification with attribution; separate individualized permission is not required for uses already covered by the stated license. Where applicable, observe the additional listed third-party conditions. These terms do not automatically establish provenance or permission for independent upstream inputs. Official listings: https://www.data.go.kr/data/15094775/openapi.do and https://www.data.go.kr/data/15094808/openapi.do .

| Scope | Evidence / unresolved |
| --- | --- |
| issuer_catalog | KRX / listing sources; financial public-data API terms changed 2026-12-17; establish actual provenance |
| market_history | Saved market inputs and FDR/other upstream lineage; library license is not market-data permission |
| regular_close | FDR and published price corroborated with KRX (v3_regular_close_prices.py); direct KRX terms apply |
| actual_money | v3_actual_money_contract.py explicitly requires provisional_personal_use_only=true; obtain permission for derived distribution |
| financial_filings | DART and reviewed annual disclosures incl. KIND; confirm applicable rights |
| valuation_inputs | EPS, FCF, market capitalization and price joins; mixed provenance |
| score_adjustments | Risk and capital deductions; same dependencies as source factors |
| short_term | Existing filter computed locally from market inputs; publish a boolean only |

Official references:
- https://openapi.krx.co.kr/contents/OPP/INFO/OPPINFO002.jsp (direct KRX restrictions and attribution)
- https://openapi.krx.co.kr/contents/OPP/DATA/OPPDATA003.jsp (redistribution contract guidance)
- https://www.data.go.kr/bbs/ntc/selectNotice.do?originId=NOTICE_0000000005216 (2026-12-17 FSC licensing change, also applies to V2)
- https://www.data.go.kr/data/15094808/openapi.do (stock quote API, third-party conditions, next business day after 13:00)
- https://opendart.fss.or.kr/intro/terms.do


## Independent cached publication (disabled)

The separate server-side publication workflow, which would replicate ranking data in this repository, remains disabled by its rights and approval gates. The UI release does not assert third-party permission or set a rights record. Do not enable independent replication without verified source-specific terms. The read-only connected health job is scheduled Mon–Sat at 06:20, 07:10, 07:42 and 07:52 KST, and weekdays at 14:20 KST (subject to Actions schedule latency). It resolves the previous KRX session with XKRX (including weekends and holidays). Each run records a `PUBLIC_MORNING_CHECK` JSON line and a job summary containing expected/observed date, actual KST observation time, and the three check results. A successful observation at or after 08:00 does not certify the deadline; review earlier records for the same audit day. No additional publication or data copies are created. Source data and proprietary scoring are not modified by this project.

## Full short-term page

The public short-term menu and legacy `?mode=short` now lead to `short-term.html`, using the personal screener's original layout, calculation and research-detail renderer. It reads the already-served personal market snapshot directly, independently of ranking coverage, and validates before replacing data. Shows derived entry/stop/first and second targets, loss/gain, ratio, observations, and 1/3/5-session candle follow-up. Separate raw close and trading-value figures are not reproduced; their validation and threshold states are shown. Refreshes on open, visibility return and every 30 minutes; retains last successful snapshot during page session. No personal repo changes.
