# Legal gate report — whichseating.com (2027-01-01)

Branch: `legal-gate-2027-01` (draft PR only; do not merge/deploy).
Operator: Joshua Israel Ventures LLC (Florida LLC). Domain: whichseating.com.
Repo: joshuaofisrael/whichseating.

## Overlapping open PRs (do not merge this gate into them)

| PR | Title | Head | Overlap note |
|---|---|---|---|
| #17 | Add sourced Broadway theatre seat guides | `cursor/broadway-theater-seat-guides-8099` | Content expansion; may need CC BY-SA / no-guarantee port if merged first |
| #16 | SEO 31 Dec: NHL sightlines, Arrowhead GEHA Field, college sidelines, Chase Center | `cursor/seo-1231-nhl-arrowhead-cf-bc42` | Venue copy / SEO; attribution notices must be reapplied after merge |
| #15 | Restore FAQ depth lost on 16 Dec and rebuild the AT&T accessible seating guide | `cursor/restore-att-accessible-depth-226a` | Venue depth; same attribution port risk |
| #14 | Deepen sourced seat guides and noindex thin venue templates | `cursor/quality-deepen-venues-c0ed` | Template/content; rebuild after this gate |
| #13 | Add a sourced shaded-seats finder for three ballparks | `cursor/shaded-seats-finder-c5db` | New guides; claims/disclaimer overlap |
| #12 | Load GA4 on every visit with Consent Mode v2 | `cursor/ga4-consent-mode-a33e` | **Direct conflict** with this gate’s conservative consent model |
| #11 | Quote official seating notes and noindex template venue pages | `cursor/venue-seating-audit-dd29` | Venue notes; attribution port risk |

## Live vs repo

Fetched live URLs on 2027-01-01. **Live is ahead of `main`/this branch for consent and ads:**

- Live homepage embeds `adsbygoogle.js` and GA4 `gtag.js` in `<head>` before any choice; beacon loads eagerly; `ads.txt` authorizes google.com; privacy text describes analytics-on-by-default outside EEA.
- This branch keeps IDs/`ads.txt`, gates GA4 + Cloudflare beacon + AdSense behind Accept, Reject/GPC, and Cookie-settings withdraw (reload). **live-only content; fix must be ported** on deploy approval.
- Live Fenway page has additional sourced FAQ/netting depth not fully mirrored in the thin/noindex template path on `main`; Wikipedia attribution gap existed on both.

## Issue table

| domain | exact URL | observed issue | priority | current evidence (short quotes, file paths) | fix made | test results | unresolved requirement / owner |
|---|---|---|---|---|---|---|---|
| whichseating.com | `/venues/*`, `/methodology/`, hubs/guides using list facts | Wikipedia list facts adapted without CC BY-SA attribution, license link, or share-alike notice | P0 | `_build/gen_data.py` hard-codes Wikipedia list URLs; venue Sources linked Wikipedia but no license; `copyright/` claimed ownership of “data compilations” | Added CC BY-SA 4.0 notice on methodology (`#cc-by-sa`), per-venue Sources (`license-note`), hubs, home; corrected copyright/terms ownership language | Build `--launch` OK; legal_pages_check 0; sample Fenway shows license-note | Counsel review of CC BY-SA adaptation scope / whether further rebuild from venue-official facts is preferred — **counsel / Joshua** |
| whichseating.com | seat-map images / ticketing charts | Risk of copied venue/ticketing seat maps | P0 | Audit: only original inline SVG “Generic bowl”; no Ticketmaster/SeatGeek embeds | No content hold required; image-policy clarifies no copied charts | Visual/code audit; license-manifest row | no finding (adequate) |
| whichseating.com | team/venue logos | Risk of unlicensed logo use | P0 | Text names only; `copyright/` / `image-policy/` state no team logos | Kept; copyright restates no logos | Code audit | no finding (adequate) |
| whichseating.com | venue titles / “best seats” / view notes | Seat/view language could read as guarantees | P0 | Titles still use “Best Seats…”; reading method existed but disclaimer lacked explicit no-guarantee | Disclaimer “No seat or view guarantees”; footer/sources/home hedges; quick label “Reading method.” | Manual copy check; disclaimer needles pass | Title SEO wording retained (avoid unrelated SEO rewrite); residual “best” framing — **Joshua** if titles should be renamed later |
| whichseating.com | `/` + all pages (live) | Nonessential tracking/ads before consent | P0 | Live: gtag + adsbygoogle + beacon before interaction (Playwright 2027-01-01) | Branch: scripts only after Accept; Reject/GPC; withdraw reloads; `page_location` without query string; equal Accept/Reject | Local US/EEA: before/reject/withdraw = no tracker requests; accept loads GA4/beacon/AdSense. Live baseline still fails until port | Port to live on approval — **Joshua**. Google-certified CMP for EEA personalized ads — **Joshua** (listed unresolved; ad_personalization stays denied) |
| whichseating.com | `/privacy/`, `/ad-disclosure/`, `ads.txt` | Policy claimed eager AdSense tags; repo had ads detached / empty ads.txt while live had seller line + scripts | P1 | Repo privacy: “Pages include the AdSense account meta tag…”. Live ads.txt had seller line | Privacy/ad-disclosure match gated behavior; restore `ads.txt` seller line; no eager HTML tags | legal_pages_check 0; check.py launch 0 | Certified CMP still missing — **Joshua** |
| whichseating.com | `/image-policy/`, concert guide image | Policy said AI photos do not depict a real person; concert PNG shows crowd; alt mismatched | P1 | `arena-concert-lower-bowl.png` night crowd; alt said daylight empty | Policy + alt corrected; still labeled AI-generated | Manual | no finding after fix (adequate for this sprint) |
| whichseating.com | accessibility (home, Fenway, methodology) | WCAG 2.2 AA target | P1 | Automated axe via Playwright | Ran axe-core on `/`, `/venues/fenway-park/`, `/methodology/` | **0 violations** on those three pages | Automation ≠ conformance; keyboard/manual SR pass not fully certified — **qualified engineer** if formal AA claim needed |
| whichseating.com | legal pages inventory | Need LLC operator, contact, terms/privacy/disclaimer/copyright/ads/image/methodology | P1 | Pages present pre-gate | Updated copy; `legal_pages_check.py` | **0 issues** | no finding (adequate) |
| whichseating.com | license inventory | No prior `license-manifest.csv` | P1 | Missing at repo root | Added `license-manifest.csv` | File present (15 asset rows + header) | Ongoing updates when new assets land — **Joshua** |
| whichseating.com | Cloudflare / deploy | Must not deploy from this sprint | monitor | Brief house rules | No deploy/wrangler/Cloudflare changes made | N/A | Deploy only after owner approval — **Joshua** |

## Tests actually run

| Test | Command / method | Result |
|---|---|---|
| Build | `python3 _build/build.py --launch` | 118 venues; 90 indexable URLs; LAUNCH |
| Site QA | `python3 _build/check.py --launch` | 0 issues |
| Legal hold scanner | `python3 _build/legal_gate.py check --no-queue` | 256 pages, 0 HOLD_REVIEW |
| Legal pages check | `python3 _build/legal_pages_check.py` | 0 issues |
| Consent (local US) | Playwright `_build/consent_test.mjs` → `http://127.0.0.1:8765` en-US/America/New_York | before/reject/withdraw: no tracker requests; accept: GA4+beacon+AdSense |
| Consent (local EEA-like) | same, de-DE/Europe/Berlin | Same pattern. **Real geo-IP cannot be simulated** |
| Consent (local GPC) | `--gpc` + `navigator.globalPrivacyControl` | Treated as reject; Accept path stays denied while GPC set |
| Consent (live baseline) | same against `https://whichseating.com` | before_interaction already loads gtag/adsbygoogle/beacon (live-only gap) |
| Accessibility | Playwright + axe-core on home, Fenway, methodology | 0 violations |
| License manifest | `license-manifest.csv` | Present; Wikipedia + images + logos + ads/analytics rows |

## Unresolved items (owners)

1. **Joshua / counsel** — Confirm CC BY-SA adaptation approach vs full rebuild from venue-official facts only.
2. **Joshua** — Deploy/port this branch over live’s eager GA4/AdSense/beacon stack (do not merge until approved).
3. **Joshua** — Install Google-certified CMP before personalized EEA/UK/CH ads; until then keep non-personalized / ad_personalization denied.
4. **Joshua** — Coordinate with overlapping PRs #11–#17 (especially #12 consent) so attribution/consent fixes are not overwritten.
5. **Qualified engineer** — Manual WCAG 2.2 AA verification beyond axe if a conformance claim is required.
6. **Counsel** — Trademark/DBA clearance for “Which Seating” (portfolio P1; not changed here).

## Explicit non-claims

This report does **not** claim zero risk, legal compliance, or WCAG conformance. Fixes are conservative release-gate remediations awaiting owner review.
