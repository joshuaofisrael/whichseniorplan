# Legal gate report — whichseniorplan.com

Branch: `legal-gate-2027-01`  
Operator: Joshua Israel Ventures LLC (Florida LLC), trade name Which Senior Plan  
Scope: P0 accuracy + regulatory education gate for current coverage year **2027**. Draft PR only. Not merged. Not deployed.  
This report does **not** claim zero risk or legal compliance.

## Overlapping open PRs (do not merge this gate into them)

| PR | Title | Head | Note |
| --- | --- | --- | --- |
| #15 | Strengthen all 51 state pages as structured Medicare education lookups | `cursor/state-medicare-education-pages-8bf6` | Pending; state-page content overlap possible |
| #14 | Dec 31 SEO: upgrade costs by year, IRMAA, give back, MA by state | `cursor/medicare-costs-irmaa-giveback-5ca9` | Pending; costs/IRMAA SEO overlap; live site already has some of this |
| #13 | Daily SEO upgrade, 29 Dec 2026 | `cursor/seo-upgrade-2026-12-29-d72b` | Pending SEO; not a legal gate |
| #12 | Load GA4 on every page with Consent Mode v2 | `cursor/ga4-consent-mode-82b3` | Pending; **conflicts** with this branch’s deny-until-accept model |
| #11 | Prepare 2027 Medicare pages without inventing unpublished limits | `cursor/year-rollover-2027-3b84` | Pending year-rollover content |

**Live vs repo:** Cloudflare Pages is ahead of `main` on licensed-agent footer text, Part D 2027 wording, extra guides (e.g. `/guides/medicare-costs-by-year/`), and a less-conservative GA loader that fetches `gtag/js` before Accept. Repo-side fixes in this PR still apply; live-only extras must be ported later if those URLs stay live.

## Official 2027 figure verification (retrieved 2027-01-01T02:34:46Z)

| Figure | Repo / branch value | Official source | Match |
| --- | --- | --- | --- |
| Part B standard premium | $209.40 | [CMS 2027 Parts A & B premiums fact sheet](https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles) (17 Nov 2026); [Medicare.gov what does Medicare cost](https://www.medicare.gov/basics/get-started-with-medicare/medicare-basics/what-does-medicare-cost) | Yes |
| Part B deductible | $292 | Same CMS + Medicare.gov pages | Yes |
| Part A hospital deductible | $1,776 | Same | Yes |
| Part A coinsurance days 61–90 / lifetime reserve / SNF 21–100 | $444 / $888 / $222 | CMS fact sheet | Yes |
| Part A premiums (30+ / &lt;30 quarters) | $328 / $597 | CMS + Medicare.gov | Yes |
| IRMAA first cliff (single / joint) | Above $112,000 / $224,000 | CMS fact sheet | Yes |
| Part B IRMAA totals / Part D add-ons | $293.10…$711.80 / $15.40…$96.40 | CMS fact sheet | Yes |
| Immunosuppressive-only Part B standard | $125.70 | CMS fact sheet | Yes |
| Part D OOP threshold | $2,400 | [Medicare.gov Part D costs](https://www.medicare.gov/health-drug-plans/part-d/basics/costs) | Yes |
| Part D deductible ceiling | $700 | Medicare.gov Part D costs | Yes |
| Part D base beneficiary premium | $41.33 | Medicare.gov Part D costs | Yes |

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved requirement / owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| whichseniorplan.com | sitewide footer / banner | Repo lacked explicit “not a licensed insurance agent” sitewide line (live already had footer sentence) | P0 | Repo banner: “Not insurance advice…” only; live footer already stated not a licensed agent | Banner + every footer now state not a licensed agent/broker; no sales/enrollment/referral pay; disclaimer section added | HTML grep: 89/89 pages contain agent disclaimer | Counsel should confirm wording; Joshua |
| whichseniorplan.com | `/guides/part-d/` and homepage cards | Current-year 2027 Part D figures under-emphasized; page led with 2026 $615 / $2,100 | P0 | Repo Part D short version used 2026 numbers; homepage card said 2026 | Part D guide + homepage cards lead with 2027 $700 / $2,400 / $41.33; 2026 kept as comparison; sources refreshed | Figures match Medicare.gov retrieval above | Live-only related guides not in repo; port later — Joshua |
| whichseniorplan.com | `/guides/medicare-costs-2027/`, `/guides/irmaa-brackets-2027/` | Figures already matched CMS; last-checked date stale vs this gate | P0 | Tables already had $209.40, $1,776, IRMAA rows matching CMS | Re-verified vs CMS/Medicare.gov; last-checked set to 1 Jan 2027 with retrieval timestamp in notes | Manual compare to CMS fact sheet: match | Monitor CMS corrections — Joshua |
| whichseniorplan.com | `/privacy/`, `/ad-disclosure/`, live GA | Policy claimed AdSense cookie serving while ads.txt empty and no `adsbygoogle`; live GA loads before consent | P0 | Privacy had “vendors… use cookies to serve ads”; live head loads `gtag/js` immediately | Privacy/ad-disclosure rewritten to match deny-until-accept + empty ads.txt; consent.js never fetches GA until Accept; GPC=Reject; equal Accept/Reject; strip `page_location` query | Consent Playwright (branch local): no gtag before Accept / after Reject / with GPC; see tests section | Certified CMP still unresolved if personalized ads ever enabled — Joshua; live GA behavior must be ported from this branch before deploy |
| whichseniorplan.com | Cloudflare beacon | Beacon loads without consent; privacy discloses cookie-less page counts | monitor | `beacon.min.js` on every page | Left intact per ID-preservation rule; disclosed in privacy/consent copy | Network shows cloudflareinsights on first load | Decide if beacon should be gated — Joshua / privacy counsel |
| whichseniorplan.com | enrollment / leads / quotes | Education-only posture already present; no quote forms | no finding | Contact page: no form; “do not take leads”; no enrollment CTA | Preserved; reinforced in disclaimer | Legal-pages check + spot read | no finding |
| whichseniorplan.com | Medicare / government logos | Image policy forbids CMS/Medicare logos; brand mark is first-party SVG | no finding | `/image-policy/`; no CMS logo assets in repo | Preserved | Asset inventory | no finding |
| whichseniorplan.com | Phone numbers | Official SHIP / Medicare / SSA / state agency numbers only; no private agent lines found | no finding | State pages cite shiphelp.org numbers; IRMAA cites 1-800-MEDICARE / SSA | Preserved; disclaimer states phones are official contacts | `legal_gate.py check --no-queue` → 0 HOLD_REVIEW | Periodic re-verify SHIP numbers — Joshua |
| whichseniorplan.com | Per-lead pay / affiliate / conflicting ads | No affiliate links; ads.txt empty; no ad units | no finding | `/ad-disclosure/`; empty `ads.txt` | Clarified reserved pub id is not live ads | Grep: zero `adsbygoogle` | no finding for current ad-free state |
| whichseniorplan.com | Accessibility WCAG 2.2 AA target | Automated baseline only | P1 | Prior consent buttons unequal styling | Consent Accept/Reject now equal primary buttons; axe on home + 2 key pages | axe results below | Manual keyboard/screenreader review still needed — Joshua / a11y reviewer |
| whichseniorplan.com | Outside images / datasets | AI thumbnails lack archived model terms | monitor | `license-manifest.csv` | Manifest created; AI labels kept | Manifest completed | Archive AI tool terms or replace assets — Joshua |
| whichseniorplan.com | Legal pages inventory | Required legal pages present | no finding | privacy, terms, disclaimer, contact, copyright, ad-disclosure, about, image-policy, editorial-policy | Updated privacy/disclaimer/ad-disclosure | Legal-pages check script: all present | no finding |

## Tests run

1. **Figure verification** against CMS and Medicare.gov (timestamp above).  
2. **`python3 _build/legal_gate.py check --no-queue`** — 0 HOLD_REVIEW.  
3. **Legal-pages check** — all nine legal/policy pages present; sitewide agent disclaimer on 89 HTML pages.  
4. **Consent Playwright** — local branch server + live domain; US and EEA-like locales; before interaction / Reject / withdraw / Accept / Sec-GPC:1 (see `LEGAL_GATE_TESTS.md` artifacts if present, else results summarized in PR).  
5. **axe-core** — `/`, `/guides/medicare-costs-2027/`, `/guides/irmaa-brackets-2027/`.  
6. **Link check** — changed legal + costs + Part D pages.  
7. **License manifest** — `license-manifest.csv` at repo root.

## Unresolved (owners)

- **Joshua / counsel:** confirm licensed-agent disclaimer wording; trademark/DBA clearance.  
- **Joshua:** port this branch’s conservative consent to live (live currently loads GA before Accept).  
- **Joshua:** Google-certified CMP before any personalized AdSense in EEA/UK/CH.  
- **Joshua:** whether Cloudflare Web Analytics should move behind consent.  
- **Joshua:** archive AI image generation terms or replace assets.  
- **Qualified reviewer:** manual WCAG keyboard/screenreader pass.  
- **Do not deploy** until owner approval.


## Latest automated results (2027-01-01T02:37:55.602Z)

- Local branch consent: zero gtag/ads requests before Accept, after Reject, and with GPC; Accept/Reject equally styled; Accept loads GA4; `dl` query-stripped after Accept.
- Live domain spot check: gtag + collect fire before interaction (live-only; must port branch consent before deploy).
- axe-core on `/`, `/guides/medicare-costs-2027/`, `/guides/irmaa-brackets-2027/`: **no violations**.
- `legal_gate.py check --no-queue`: 0 HOLD_REVIEW.
- Link check on changed pages: CMS/Medicare.gov OK; SSA premiums URL returned HTTP 403 to this runner (page still cited; access not verified here).
