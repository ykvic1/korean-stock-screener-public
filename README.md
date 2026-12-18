# Public V1.0 — pre-release interface preview

Requested destination: ykvic1/korean-stock-screener-public. The earlier /screener site is a separate repository, not this destination. No rankings are committed by this preparation; first publication requires verified source rights. Personal collection, scoring and 08:00 operations are unchanged.

## Preview mode

The main page is a usable preview with deterministically generated fictional names, codes, prices, scores and rank histories. It never fetches market data by default. The short-term menu demonstrates the original search controls and hypothetical plans; comparison, detailed scores and mobile layout are included. The explicit future `?view=live` path supports only verified allowed fields when a real rank file has been published. No actual production data is committed and no launch is assumed. Live publishing additionally requires the separate `PUBLIC_V1_LAUNCH_APPROVED=true` variable, not set during preview development. Do not enable it without an explicit launch decision.

Local rank preview: choose a compatible `public-screener-1` JSON file from your device. The page validates and projects fields in memory, does not upload or persist the file, and can restore the fictional example. Detailed price-dependent filters remain disabled for files that contain only derived rank fields.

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

## Release procedure

The repository uses a read-only source checkout and its own job-scoped GITHUB_TOKEN, not a personal access token. Enable only after every scope is documented (actual providers, covered derived output, reference and review expiry). Set the repository secret PUBLIC_V1_RIGHTS_JSON as specified by scripts/check-public-rights.py and variable PUBLIC_V1_ENABLED=true **only after confirmation**. An absent variable is disabled; no live source is obtained or artifact staged. The other public repository and the source repository workflow must remain disabled to avoid duplicate posting. Synthetic tests run on code changes; no provider calls. Scheduled KST refresh checks are Tue–Sat 07:22, 07:39, 07:52 and weekday 14:20, subject to Actions scheduling latency. Manual dispatch after verified rights tests the initial no-prior-file bootstrap. The publish job rechecks the rights and current source blob IDs, then compares live Pages bytes. It retains a last-good snapshot if validation fails before mutation.

Public fields: issuer code/name/market, own score and rank, five section scores, boolean short-term qualification. No raw prices, turnover, trade volumes, detailed entry/stop/target price, or history enabled. One-month rank history is supported separately, but disabled unless PUBLIC_V1_HISTORY_ENABLED=true and the same secret explicitly includes the history field and reviewed rank_history scope. Detailed short-term raw fields remain excluded. Do not treat this package or green synthetic tests as legal authorization or proof of a successful real daily refresh.

## Connected preview (read-only)

`?view=connected` automatically reads the already-served personal Pages operational score, rank history and market snapshot, verifies roster, model, transaction date and rank-history source digest, then renders derived ranks and the existing short-term formula locally in the browser. No new raw or derived ranking file is committed or uploaded, and the launch gate remains off. Refresh on page open, visibility return and every 30 minutes while visible; on failure keep the last validated result in the open tab, never substitute demo data. The separate read-only health job checks the same online data on scheduled triggers and push, printing aggregate counts only. The embedded short-term calculation is a copy of the personal source at development time; future algorithm changes require synchronization. Detailed raw provider values are not displayed; source market data is fetched into browser memory to calculate the filter and reference prices. This is a preview, not a private access-controlled site or formal launch.
