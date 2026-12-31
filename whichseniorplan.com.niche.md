# whichseniorplan.com niche notes (created 16 Nov 2026 by the central SEO run)

## STANDING COMPLIANCE RULE (Joshua, 29 Dec 2026)
- Keep whichseniorplan.com compliant with all Medicare-related regulations. General education only: no plan sales and no individual plan recommendations.
- No per-lead or referral pay from plans, agents or brokers (would trigger CMS third-party marketing organization rules). No Medicare, CMS or Social Security logos, government-style seals, or implied endorsement.
- Keep sitewide disclaimers on every page, including the top independence banner and this footer sentence, also on /disclaimer/: "Which Senior Plan is not a licensed insurance agent or broker, does not sell or enroll anyone in plans, and does not receive compensation from insurers, agents or brokers for referrals."
- Outreach emails must remain CAN-SPAM compliant. Check these requirements before every deploy.

## DAILY CONTENT PLAN (Joshua, 29 Dec 2026)
- Verdict: LESS OFTEN for new pages. About 2 upgrades a week of existing guides and state pages, plus a new guide only for a real query gap. This is a high RPM site (2x resources), so the 2x goes into depth.
- Evidence (GSC): weekly impressions spiked to 32,917 in the week of 23 Nov, then fell to 6,925, 3,139, 1,209 and 2,284. 1,803 queries and 59 pages with impressions in the last 28 days, up from 369 queries, with 132 striking distance queries. 66 sitemap URLs (40 /guides/, 14 /states/). /guides/ship-counseling/ earns 4,773 impressions at position 7, while state pages and comparison guides sit at positions 70 to 90 (medicare arizona 86, special needs plans 80, how to compare plans 73).
- Why not daily: the topics people search already have pages; the problem is position and depth, not missing pages. Medicare is YMYL, plan by plan or insurer pages are barred by this site's rules, and daily new pages would drift into near duplicates of the guides and state pages.
- What gets added: upgrade 2 existing pages a week that have striking distance or high impression queries at weak positions: direct answer first, the current year's CMS, Medicare.gov or SSA figures with the year shown, and links to SHIP. Priority: /guides/medicare-advantage-star-ratings/, /guides/special-needs-plans/, /guides/how-to-compare-plans/, /guides/medicare-costs-by-year/, and state pages with impressions (Arizona, Alaska, Tennessee, Iowa, Pennsylvania, Florida) with official state SHIP and Medicaid facts, never a name swap. Add at most 1 new guide a week, only when a GSC query cluster has no page (for example "medicare increase for 2027 by state", position 15).
- Seasonal: when CMS publishes the next year's premiums, deductibles and IRMAA brackets, update the dated cost pages with the real new figures.
- Quality bar: never tell people which plan to choose; point to SHIP and Medicare.gov; figures only from CMS, Medicare.gov or SSA with the year; original, 500+ words, no filler, no near duplicates, keep GA4, the Cloudflare beacon and any AdSense code; no unrequested third party backlinks; no cosmetic date edits. The Personal assistant does this work itself and never wakes site bots.
- One deploy per site per ET day: check /workspace/seo-central/deploy-log/<date>.txt first; if the site already deployed today, stage the change in pending-<next day>.txt.
- Thin usage: 1 upgrade a week.

Repo joshuaofisrael/whichseniorplan (launch copy /workspace/new-sites/launch/whichseniorplan). Rules in ../site-seo-rules.md. Launch log: /workspace/new-sites/LAUNCH-STATUS.md.

## Search rules for this site (approved 16 Nov 2026)
Rule numbers refer to 'Search-growth rules' in ../site-seo-rules.md. This section wins over the generic list. Data: ../../seo/search-audit-all-sites-2026-11-16.md (7d = 10-16 Nov UTC, landing pages only, no GSC queries yet).
Site: plain English Medicare and Medicaid guides (16 /guides/, 52 /states/). No plan sales. Launched 16 Nov; no search data yet.
APPLY (cautiously)
- R2: titles answer ("When is Medicare open enrollment? Oct 15 to Dec 7").
- R3: highest priority. Costs, deadlines and premiums change every year (medicare-costs-2026 already dated); each dated page needs an update owner when CMS publishes the next year's numbers.
- R11 (limited): state pages for Medicaid/SHIP contacts only with official state facts, e.g. "Florida SHIP: free Medicare counseling contact". No plan-by-plan or insurer pages.
- R6: guide to state page to SHIP.
- R9: standard; state pages must not be the same paragraph with a name swap.
SKIP
- R11 per insurance plan or carrier: would be plan advice/marketing and hits CMS marketing rules. R7/R4/R8: new site. R10: not news.
GUARDRAILS
- Never tell people which plan to choose; point to SHIP and Medicare.gov. Anything that reads like personal advice is HOLD_REVIEW.
- Figures only from CMS/Medicare.gov/SSA with the year shown.

## 17 Nov 2026 SEO batch
- Live (homepage 200 over https); added to the daily mechanical check from today. No real breaks (homepage, sitemap.xml, robots.txt 200; sitemap URLs 200, self canonical, no stray noindex, no future lastmod; 83 sitemap URLs). GA4 and Cloudflare beacon present on the homepage.
- No brief: new sites are mechanical only in the central run.
- Weekly traffic: no JI_Ventures_Traffic.xlsx DailyViews row yet.

## Priority moves (added 18 Nov 2026, Joshua approved)
For today's 11 AM ET batched daily SEO run (routine id batched-daily-seo-for-all-sites). The run must read and act on this section. Apply only what fits the "Search rules for this site" section in this file; that section still wins over the generic list. No backlink outreach or link swaps. Never delete analytics data. Keep every tracker (Cloudflare beacon + GA4) on every page, including new or retitled pages. Images from the photo bank first; never Higgsfield. Full list: /workspace/seo-central/briefs/2026-11-18-priority-moves.md.

- Make sure this site is submitted in Search Console (property + sitemap) if GSC is accessible in this run, and ping the sitemap / changed URLs with IndexNow (R8). Record the outcome (submitted, already submitted, or GSC not accessible).
- Keep publishing useful pages that fit this site's Search rules and guardrails; do not pad or spin near-duplicates (R1/R9). After each publish: sitemap lastmod, IndexNow for changed URLs only, trackers on the new page, photo bank first.
- Note: recent traffic spikes on the nine which-sites are likely crawlers (almost all no-referrer), not proven human search traction. Do not treat those spikes as R4 "copy what wins" evidence until Google (or another search referrer) is sending visits.
- Extra guardrail: never tell people which plan to choose; point to SHIP and Medicare.gov. Figures only from CMS/Medicare.gov/SSA with the year shown.

## 18 Nov 2026 SEO batch
- Mechanical check: no real breaks (homepage, sitemap.xml, robots.txt 200; sitemap URLs 200, self canonical, no stray noindex, no future lastmod; 83 sitemap URLs). Mechanical only; Cursor cloud agents are on priority moves for the which* sites today.
- New gap ideas: none added in this lean run.
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 11 to 17 Nov 48 (7 days with data) vs 4 to 10 Nov 0 (1 days with data); last logged 2026-11-17 = 43. The logger has caught up (rows through 17 Nov for every site), so these figures are real. (first week live, launched 16 Nov.)

- Covered/changed 18 Nov 2026 (batched SEO priority move, cloud agent bc-c63c1826-c727-594f-a0b8-298cb6ec7876): https://whichseniorplan.com/guides/medicare-give-back-benefit/, https://whichseniorplan.com/guides/pace-program/

## Link asset
- Status: none (section added 19 Nov 2026 by the central SEO run).
- Idea: Medicare costs by year table. A year-by-year table of Part B premium/deductible, Part A deductible and Part D cap from CMS fact sheets, updated each November.
- Rule: built from primary sources, kept updated, easy to cite/embed; passive promotion only (no outreach, swaps or paid links).

## 19 Nov 2026 SEO batch
- Mechanical check: no real breaks (homepage, sitemap.xml, robots.txt 200; sitemap URLs 200, self canonical, no stray noindex, no future lastmod).
- Compliance (compliance.md, live sample): articles lack a news-photo thumbnail linking to the image policy; engagement: a related next-reads with thumbnails; AdSense code not on site and ads.txt 404.
- Brief: yes, see /workspace/seo-central/briefs/2026-11-19.md (Medicare costs 2027).
- New gap ideas (checked against live sitemap 19 Nov): Medicare costs 2027; IRMAA brackets explained; Medicare Part B late enrollment penalty.
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 12 to 18 Nov 61 (7 days with data) vs 5 to 11 Nov 0 (2 days with data); last logged 2026-11-18 = 13.

## Covered 2026-11-19 (batched SEO, Cursor)
- https://whichseniorplan.com/guides/medicare-costs-2027/ | 2027 Medicare Part B Premium Is $209.40 | PR #4 2d445b3 | gate pass | 200 | IndexNow 200
- Refreshed medicare-costs-2026; AdSense meta/script, ads.txt, image-policy live. Open [needs image] PRs #5 give-back, #6 PACE.
- PR #5 76449a0 (squash-merged): https://whichseniorplan.com/guides/medicare-give-back-benefit/ now has AI-labeled hero thumbnail /assets/images/calculator-tax-forms.png (+ -thumb) linking to /image-policy/, plus next-reads with thumbs | deploy.sh --launch pass, legal gate 87/0 | 200 | IndexNow 200
- PR #6 4734654 (squash-merged): https://whichseniorplan.com/guides/pace-program/ hero /assets/images/household-finances-paperwork.png (+ -thumb) and next-reads | deploy.sh --launch pass, legal gate 87/0 | 200 | IndexNow 200

## 20 Nov 2026 SEO batch
- Mechanical check: no real breaks unless noted (homepage, sitemap.xml, robots.txt 200; sitemap URLs 200 (large sitemaps sampled), self canonical, no stray noindex in sitemaps, no future lastmod).
- Compliance (compliance.md, live sample 20 Nov): point every photo caption to /image-policy/.
- Brief: yes, see /workspace/seo-central/briefs/2026-11-20.md (IRMAA 2027: the income brackets that raise Part B and Part D premiums, /guides/irmaa-brack).
- New gap ideas (checked against live sitemap 20 Nov): IRMAA brackets 2027. Dropped: Medicare Part B late enrollment penalty (already live as part of /guides/general-enrollment-and-penalties/; upgrade it instead).
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 13 to 19 Nov 88 (7 days with data) vs 6 to 12 Nov 0 (3 days with data); last logged 2026-11-19 = 27.

## 21 Nov 2026 SEO batch
- Mechanical check: no real breaks unless noted (homepage, sitemap.xml, robots.txt 200; sitemap URLs 200 (large sitemaps sampled), self canonical, no stray noindex in sitemaps, no future lastmod).
- Compliance (compliance.md, live sample 21 Nov): point every photo caption to /image-policy/.
- Brief: yes, see /workspace/seo-central/briefs/2026-11-21.md (Medigap guaranteed issue rights: the situations where an insurer must sell you a Medigap p).
- New gap ideas (checked against live sitemap 21 Nov): Medicare Advantage star ratings explained; Medicare and employer coverage after 65.
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 13 to 19 Nov 88 (7 days with data) vs 6 to 12 Nov 0 (3 days with data); last logged 2026-11-19 = 27 (sheet not updated past 19 Nov).

## 24 Nov 2026 SEO batch
- Compliance (compliance.md, live sample 24 Nov): none.
- Work: ad-disclosure no-ads wording (2d645e9) deployed 11:00, IndexNow 200.
- Traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pv): 23 Nov 4 vs 22 Nov 2; 17–23 Nov 95 vs 10–16 Nov 5.

## 25 Nov 2026 SEO batch
- Compliance (compliance.md, live sample 25 Nov): none.
- Work: mechanical check only (scarce mode).
- Traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pv): 24 Nov 1 vs 23 Nov 4; 18–24 Nov 53 vs 11–17 Nov 48.

## Covered 2026-11-25
https://whichseniorplan.com/guides/medicare-advantage-star-ratings/ | What do Medicare Advantage star ratings mean? | CMS 2026 Star Ratings Fact Sheet + Technical Notes, opened 25 Nov; legal gate 0 | 200 | IndexNow 200
https://whichseniorplan.com/guides/medicare-and-employer-coverage-after-65/ | How Medicare works with employer coverage after 65 | Medicare.gov Working past 65, Who pays first, CMS pub 02179, opened 25 Nov; legal gate 0 | 200 | IndexNow 200
Dropped from the 21 Nov gap list: Medicare Advantage star ratings explained; Medicare and employer coverage after 65.

## 27 Nov 2026 SEO batch
- Compliance (compliance.md, live sample 27 Nov): engagement: c compare/check-another box.
- Work: d65a88a: NEW /guides/medicare-and-hsa/ (IRS Pub 969, Medicare.gov) and /guides/medicare-for-kidney-failure-esrd/ (CMS); REFRESH special enrollment periods; deployed, IndexNow 200.
- Traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pv): 26 Nov 2 vs 25 Nov 1; 20–26 Nov 16 vs 13–19 Nov 88.
- Covered 27 Nov 2026 (batched SEO):
  - https://whichseniorplan.com/guides/medicare-and-hsa/ | NEW (IRS Pub 969, Medicare.gov working past 65)
  - https://whichseniorplan.com/guides/medicare-for-kidney-failure-esrd/ | NEW (CMS ESRD booklet)
  - https://whichseniorplan.com/guides/special-enrollment-periods/ | REFRESH (CMS FS3)
- New gap ideas (27 Nov): Medicare and COBRA timing; Medicare Savings Programs 2027 limits once CMS/state pages publish. Note: build.py is NOINDEX/incomplete; add pages statically.
- Covered 30 Nov 2026 (batched SEO):
  - https://whichseniorplan.com/guides/special-needs-plans/ | NEW (Medicare.gov SNP + Medicare & You 2027, 30 Nov)
  - https://whichseniorplan.com/guides/medicare-give-back-benefit/ | REFRESH (CMS 2027 Part B $209.40)
- GSC top queries, 28 days to 29 Nov, positions 5-30 (Monday pull 30 Nov, partial: API sample):
  - "1-877-839-2675" | whichseniorplan.com/guides/ship-counseling/ | 1.0 imp, 0.0 clicks, pos 8.0
  - "alaska medicare phone number" | whichseniorplan.com/states/alaska/ | 1.0 imp, 0.0 clicks, pos 16.0
  - "ship medicare counseling" | whichseniorplan.com/guides/ship-counseling/ | 1.0 imp, 0.0 clicks, pos 8.0
  - "ship medicare near me" | whichseniorplan.com/guides/ship-counseling/ | 1.0 imp, 0.0 clicks, pos 12.0
  - "shiwyp" | whichseniorplan.com/guides/ship-counseling/ | 1.0 imp, 0.0 clicks, pos 6.0
  - "social security give back benefit" | whichseniorplan.com/guides/medicare-give-back-benefit/ | 1.0 imp, 0.0 clicks, pos 7.0
- Pages per visit, Cloudflare RUM 23-29 Nov 2026 (bot=0, real domain): 1.00 (13 pageviews / 13 visits)
- Covered 1 Dec 2026 (batched SEO, run-1201-seo):
  - https://whichseniorplan.com/guides/medicare-costs-by-year/ | NEW link asset (CMS/Federal Register Part A/B costs 2020-2027 + CSV /data/medicare-costs-by-year.csv)
  - https://whichseniorplan.com/states/alaska/ | REFRESH (SHIP numbers re-checked)
  - 47 state pages | title refresh '<State> Medicare Help Line: <program> at <phone>'
- Gap ideas (1 Dec 2026):
  - Medicare IRMAA brackets by year (CMS) as a second data table on the link asset
  - Part D base beneficiary premium by year
- Link asset (1 Dec 2026): LIVE, https://whichseniorplan.com/guides/medicare-costs-by-year/ + CSV.

## 2 Dec 2026 SEO batch
- Mechanical check: no real breaks (homepage, sitemap.xml, robots.txt 200; sitemap URLs 200, self canonical, no stray noindex, no future lastmod).
- Covered 2 Dec 2026 (batched SEO, run-1202-seo):
  - https://whichseniorplan.com/guides/medicare-advantage-plans-by-state-2027/ | NEW link asset (CMS 2027 landscape fact sheets: 5,855 MA plans vs 5,968 in 2026; state table + CSV)
  - https://whichseniorplan.com/states/alaska/ | REFRESH (MA section: none sold, SHIP help)
  - https://whichseniorplan.com/guides/medicare-costs-by-year/ | Dataset license added (GSC warning)
- Gap ideas (2 Dec 2026):
  - Medicare Part D plans by state 2027 (same CMS landscape PDF)
  - Medicare Advantage plans by county for the largest states (CMS landscape files)
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 25 Nov to 1 Dec 10 (7 days with data) vs 18 to 24 Nov 53 (7 days with data) (-82%); last logged 2026-12-01 = 0.

## 3 Dec 2026 SEO batch
- Mechanical check: no real breaks (homepage, sitemap.xml, robots.txt 200; sitemap URLs 200, self canonical, no stray noindex, no future lastmod).
- Not edited 3 Dec (scarce mode: deployed by a morning routine or staged to pending-2026-12-04.txt).
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 26 Nov to 2 Dec 10 (7 days with data) vs 19 to 25 Nov 41 (7 days with data) (-76%); last logged 2026-12-02 = 1.

## 4 Dec 2026 SEO batch
- Mechanical check: no real breaks (homepage, sitemap.xml, robots.txt 200; every sitemap URL 200, self canonical, no stray noindex per smaudit 4 Dec).
- Covered 4 Dec 2026 (batched SEO, run-1204-seo):
  - https://whichseniorplan.com/guides/irmaa-brackets-by-year/ | NEW (CMS fact sheets 2019/2020, Federal Register 2021-25050 and 2022-21090, SSA POMS HI 01101.020 rev 12/02/2026)
  - https://whichseniorplan.com/guides/open-enrollment/ | REFRESH (Dec 7 deadline, MA OEP, 5 star SEP)
- Gap ideas (4 Dec 2026):
  - Part D IRMAA by year table (same CSV method)
  - Medicare Part B premium by year page refresh after the 2027 notice
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 27 Nov to 3 Dec 12 (7 days with data) vs 20 to 26 Nov 16 (7 days with data) (-25%); last logged 2026-12-03 = 4.

## 5 Dec 2026 SEO batch
- Mechanical check: no real breaks (homepage, sitemap.xml, robots.txt 200; sampled URLs 200, self canonical, no stray noindex).
- Covered 5 Dec 2026 (batched SEO, run-1205-seo):
  - /guides/part-d-irmaa-by-year/ | NEW (morning part of run)
  - /guides/part-d/ | REFRESH
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 28 Nov to 4 Dec 11 (6 days with data) vs 21 to 27 Nov 14 (7 days with data) (-21%); last logged 2026-12-03 = 4.

## 6 Dec 2026 SEO batch
- Mechanical check: no real breaks (homepage, sitemap.xml, robots.txt 200; sampled URLs 200, self canonical, no stray noindex).
- Covered 6 Dec 2026 (batched SEO, run-1206-seo):
  - https://whichseniorplan.com/guides/part-d-plans-by-state-2027/ | NEW (CMS 2027 Part D state fact sheets, 56 places, + CSV)
  - Tennessee, Pennsylvania, Iowa and Florida state pages | REFRESH (2027 plans box)
- Gap ideas (6 Dec 2026):
  - 'ship' query (36k impressions, pos 7.9) lands on /guides/ship-counseling/: add a clear SHIP counseling vs cruise ship disambiguation line in the intro
  - Compare plans pages sit near pos 80: add a 2027 plan count by county lookup
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 29 Nov to 5 Dec 12 (7 days with data) vs 22 to 28 Nov 13 (7 days with data) (-7%); last logged 2026-12-05 = 3.

## 7 Dec 2026 SEO batch (Monday)
- Mechanical check: no real breaks (homepage, sitemap.xml, robots.txt 200; every sitemap URL 200, self canonical, no stray noindex per smaudit 7 Dec).
- Covered 7 Dec 2026 (batched SEO, run-1207-seo):
  - Arizona, DC, California and Wisconsin state pages | REFRESH (2027 plan numbers box)
  - https://whichseniorplan.com/guides/medicare-savings-programs/ | REFRESH (Medicare.gov re-read 7 Dec; when the 2027 limits change)
  - TN, PA, IA, FL, AK state pages | CORRECTION (OEP closes 7 Dec; MA OEP 1 Jan to 31 Mar 2027 wording)
- Gap ideas (7 Dec 2026):
  - Swap 2026 MSP limits for 2027 once CMS publishes them
  - Remove OEP 'closes 7 Dec' wording on 8 Dec (MA OEP only)
- GSC top queries, 28 days (impressions with 0 to 1 clicks, positions 5 to 30):
  - '2020 medicare part b premium' 4 imps, 0 clicks, pos 18.0 (whichseniorplan.com/guides/medicare-costs-by-year/)
  - '2020 medicare part b premiums' 4 imps, 0 clicks, pos 19.5 (whichseniorplan.com/guides/medicare-costs-by-year/)
  - 'dc medicare phone number' 4 imps, 0 clicks, pos 11.5 (whichseniorplan.com/states/district-of-columbia/)
  - '2020 irmaa brackets' 3 imps, 0 clicks, pos 11.0 (whichseniorplan.com/guides/medicare-costs-by-year/)
  - '2027 medicare rates' 3 imps, 0 clicks, pos 25.7 (whichseniorplan.com/guides/medicare-costs-2027/)
- Pages per visit, Cloudflare RUM 30 Nov to 6 Dec 2026 (bot=0, real domain): 1.06 (18 pageviews / 17 visits)
- Weekly traffic (JI_Ventures_Traffic.xlsx DailyViews, non-bot pageviews): 30 Nov to 6 Dec 18 (7 days with data) vs 23 to 29 Nov 13 (7 days with data) (38%); last logged 2026-12-06 = 8.

## 9 Dec 2026 (batched SEO, run-1209-seo)
- Mechanical check: no real breaks (check.out, smaudit every sitemap URL 9 Dec).
- Covered 9 Dec:
  - https://whichseniorplan.com/states/arizona/ | REWRITE + UN-NOINDEX (azship.org county offices, intake form, 2027 plan lists)
  - https://whichseniorplan.com/states/district-of-columbia/ | REWRITE + UN-NOINDEX (dacl.dc.gov counseling scope, address, hours)
- Gap ideas (9 Dec):
  - how-to-compare-plans guide (173 imps): concrete worked comparison
- Weekly traffic (JI_Ventures_Traffic.xlsx, non-bot pageviews): 2 to 8 Dec 31 vs 25 Nov to 1 Dec 10 (+210%); last logged 2026-12-08 = 7.

## 11 Dec 2026 SEO batch (Friday)
- Mechanical check: no real breaks; stale and expired date scan run (new permanent rule).
- Covered 11 Dec 2026 (run-1211-seo):
  - https://whichseniorplan.com/guides/how-to-compare-plans/ | NEW SECTION (worked comparison table)
  - https://whichseniorplan.com/guides/medicare-advantage-open-enrollment/ | NEW SECTION (2027 dates by request month)
- Weekly traffic (JI_Ventures_Traffic.xlsx, Pageviews non-bot): 35 for 4 to 10 Dec vs 12 for 27 Nov to 3 Dec (+192%); latest day 2026-12-10: 7.

## 14 Dec 2026 SEO batch (Monday)
- Mechanical check: no real breaks (check.py, smaudit every sitemap URL, exposescan clean; github.io strings on humanoidbeat and highermathguide are cited sources).
- Gap ideas (14 Dec 2026):
  - California page and costs by year page already answer their top queries (HICAP number in title; 2020 premium row); positions 16 to 24 look like authority, not content gaps
- GSC top queries, 28 days 15 Nov to 12 Dec (impressions with 0 to 1 clicks, positions 5 to 30):
  - '2020 medicare part b premium' 6 imps, 0 clicks, pos 16.2 (whichseniorplan.com/guides/medicare-costs-by-year/)
  - '2023 irmaa brackets' 5 imps, 0 clicks, pos 24.6 (whichseniorplan.com/guides/irmaa-brackets-by-year/)
  - '2020 medicare part b premiums' 4 imps, 0 clicks, pos 19.5 (whichseniorplan.com/guides/medicare-costs-by-year/)
  - 'best medicare advantage plans by state 2027' 4 imps, 0 clicks, pos 16.2 (whichseniorplan.com/guides/medicare-advantage-plans-by-state-2027/)
  - 'dc medicare phone number' 4 imps, 0 clicks, pos 11.5 (whichseniorplan.com/states/district-of-columbia/)
- Pages per visit, Cloudflare RUM 7 to 13 Dec 2026 (bot=0, real domain, sweeps subtracted): 1.10 (33 pageviews / 30 visits)

## 21 Dec 2026 SEO batch (Monday, run-1221-seo)
- GSC top queries, 28 days 21 Nov to 18 Dec 2026 (positions 5 to 30, sorted by impressions; format: position | impressions | clicks | query | page):
  - 15.3 | 20 impr | 0 clk | medicare increase for 2027 by state | whichseniorplan.com/guides/medicare-advantage-plans-by-state-2027/
  - 28.8 | 13 impr | 0 clk | medicare give back program | whichseniorplan.com/guides/medicare-give-back-benefit/
  - 22.3 | 12 impr | 0 clk | list of medicare advantage plans by state | whichseniorplan.com/guides/medicare-advantage-plans-by-state-2027/
  - 10.2 | 9 impr | 0 clk | medicare part b premium 2020 | whichseniorplan.com/guides/medicare-costs-by-year/
  - 7.3 | 8 impr | 0 clk | irmaa brackets 2020 | whichseniorplan.com/guides/irmaa-brackets-by-year/
  - 9.1 | 7 impr | 0 clk | medicare part b premium 2022 chart | whichseniorplan.com/guides/medicare-costs-by-year/
  - 16.2 | 6 impr | 0 clk | 2020 medicare part b premium | whichseniorplan.com/guides/medicare-costs-by-year/
  - 11.8 | 6 impr | 0 clk | dc medicare phone number | whichseniorplan.com/states/district-of-columbia/
  - 5.8 | 6 impr | 0 clk | medicare part b premium by year | whichseniorplan.com/guides/medicare-costs-by-year/
  - 5.2 | 6 impr | 0 clk | medicare part b premium history chart | whichseniorplan.com/guides/medicare-costs-by-year/
  - 23.7 | 6 impr | 0 clk | medicare phone number florida | whichseniorplan.com/states/florida/
  - 27.0 | 6 impr | 0 clk | medicare premiums 2020 | whichseniorplan.com/guides/medicare-costs-by-year/
  - 10.4 | 5 impr | 0 clk | 2020 irmaa brackets | whichseniorplan.com/guides/medicare-costs-by-year/
  - 24.6 | 5 impr | 0 clk | 2023 irmaa brackets | whichseniorplan.com/guides/irmaa-brackets-by-year/
  - 12.0 | 5 impr | 0 clk | give back benefit medicare | whichseniorplan.com/guides/medicare-give-back-benefit/
  - 24.2 | 5 impr | 0 clk | give back plans | whichseniorplan.com/guides/medicare-give-back-benefit/
  - 11.2 | 5 impr | 0 clk | medicare advantage plans with give back benefit | whichseniorplan.com/guides/medicare-give-back-benefit/
  - 8.0 | 5 impr | 0 clk | medicare cash back benefit | whichseniorplan.com/guides/medicare-give-back-benefit/
  - 22.4 | 5 impr | 0 clk | medicare cash back program | whichseniorplan.com/guides/medicare-give-back-benefit/
  - 25.4 | 5 impr | 0 clk | medicare dates | whichseniorplan.com/guides/enrollment-periods/
- Pages per visit, Cloudflare RUM 14 to 20 Dec 2026 (bot=0): not pulled on 21 Dec. The Cloudflare connector is not authorized for the analytics account and the analytics token is not available to this run.

- Covered 22 Dec 2026 (Step 2, run-1222-seo, box route): https://whichseniorplan.com/guides/medicare-give-back-benefit/ | UPGRADE (plain English Part B give back explainer: how it works, who can get it, how to check on Medicare.gov, citing Medicare.gov publication and 42 CFR 408.21; related next reads with thumbnails); https://whichseniorplan.com/guides/medicare-advantage-plans-by-state-2027/ | UPGRADE (direct answer from CMS 2027 state fact sheet figures already on the page, state links; related next reads with thumbnails); https://whichseniorplan.com/states/district-of-columbia/ and https://whichseniorplan.com/states/florida/ | REFRESH (1-800-MEDICARE 1-800-633-4227, TTY 1-877-486-2048 from Medicare.gov; DC SHIP 202-727-8370 and Florida SHINE 1-800-963-5337 TTY 1-800-955-8770 from shiphelp.org; last checked 22 Dec 2026; phone dashes removed from titles/meta). Deploy c7170c6a. IndexNow 200.


## 27 Dec 2026 weekly note (run-1227-seo)
- Weekly traffic (JI_Ventures_Traffic.xlsx, Pageviews non-bot): 50 for 20 to 26 Dec (7 days with data) vs 21 for 13 to 19 Dec (7 days with data) (+138%); 26 Dec: 4.
- Gap ideas (27 Dec 2026): /guides/ship-counseling/ still carries 33,638 impressions at position 8.0 with 0 clicks; /guides/part-d-irmaa-by-year/ (position 25.5), /guides/medicare-and-cobra/ (24.4), /guides/medigap-plan-letters/ (21.5) and /guides/switching-from-medicare-advantage-to-original-medicare/ (20.1) sit just outside positions 8 to 25 or at the edge.

## 29 Dec 2026 GSC top queries (catch-up for the interrupted 28 Dec Monday pull)
Search Console, 29 Nov to 26 Dec 2026. Sorted by clicks, then impressions.
- "medicare advantage" | /guides/medicare-advantage/ | 0 clicks, 71 impressions, position 28.7
- "medicare advantage star ratings" | /guides/medicare-advantage-star-ratings/ | 0 clicks, 67 impressions, position 72.1
- "medicare arizona" | /states/arizona/ | 0 clicks, 62 impressions, position 85.8
- "medicare coverage arizona" | /states/arizona/ | 0 clicks, 52 impressions, position 88.5
- "medicare advantage plan star ratings" | /guides/medicare-advantage-star-ratings/ | 0 clicks, 47 impressions, position 74.0
- "+medicare +special +needs +website +2021" | /guides/special-needs-plans/ | 0 clicks, 36 impressions, position 86.3
- "alaska medicare advantage" | /states/alaska/ | 0 clicks, 33 impressions, position 76.5
- "arizona medicare" | /states/arizona/ | 0 clicks, 32 impressions, position 88.6
- "best way to compare medicare plans" | /guides/how-to-compare-plans/ | 0 clicks, 32 impressions, position 83.8
- "iowa medicare" | /states/iowa/ | 0 clicks, 32 impressions, position 84.2
- New gap idea (29 Dec): IRMAA queries split across the historical table, the 2027 page and the Part D page: explain on each page which question it answers. Part B premium history queries would benefit from links to each year.

- New gap idea (30 Dec 2026): Expand /guides/medicare-give-back-benefit/ with a neutral Medicare.gov explanation of how Part B premium reductions work, without recommending any plan. On /guides/medicare-advantage/, separate the general definition from links to detailed guides.

- New gap idea (31 Dec 2026): Add a neutral 2027 Medicare calendar explaining which enrollment periods apply during the year, based on Medicare.gov, without recommending any plan.

## Covered 31 Dec 2026 (batched SEO, Step 2, run-1231-seo)
- https://whichseniorplan.com/guides/medicare-costs-by-year/ | UPGRADE + REFRESH (CMS 2027 Part B $209.40 / deductible $292 / Part A $1,776 verified 31 Dec; CTR title; what changed at start of 2027; mid+end next reads; GSC positions 8 to 25)
- https://whichseniorplan.com/guides/irmaa-brackets-by-year/ | UPGRADE (SSA POMS HI 01101.020 two year lookback; 2020/2023/2027 examples; mid+end next reads)
- https://whichseniorplan.com/guides/medicare-give-back-benefit/ | UPGRADE (Medicare.gov Part B premium reduction wording; 42 CFR 408.21; mid+end next reads; general education only)
- https://whichseniorplan.com/guides/medicare-advantage-plans-by-state-2027/ | UPGRADE (plan counts vs federal Part B increase clarification; mid next reads; links to costs by year)
- Internal links from: /guides/medicare-costs-2027/, /guides/irmaa-brackets-2027/, /guides/medicare-advantage/, /guides/how-to-compare-plans/
