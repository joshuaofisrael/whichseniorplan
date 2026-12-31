"""State Medigap rule notes for structured state pages.
Facts paraphrased from the NAIC state chart dated 11 May 2026
(medigapbdayruleandunder65chart.pdf) and from primary state pages already
cited in state_extras.py. No plan names or premiums.
"""

NAIC_CHART = (
    "NAIC state Medigap birthday rule and under-65 chart (11 May 2026)",
    "https://content.naic.org/sites/default/files/inline-files/medigapbdayruleandunder65chart.pdf",
)

# kind: birthday | continuous | anniversary | aep_switch | federal_only | waived_design
# under65: yes | no | limited | waived | unknown
RULES = {
    "alabama": {
        "kind": "federal_only",
        "under65": "no",
        "summary": "Alabama follows the federal Medigap open enrollment window. The NAIC chart dated 11 May 2026 lists no birthday rule and no state requirement that companies sell Medigap to people under 65.",
        "detail": "Outside the federal six month window that starts when you are 65 or older and enrolled in Part B, a company can ask health questions unless a federal guaranteed issue right applies. Ask the state SHIP program before you assume a later switch is available without underwriting.",
    },
    "alaska": {
        "kind": "federal_only",
        "under65": "no",
        "summary": "Alaska has no Medigap birthday rule on the NAIC chart dated 11 May 2026, and no statewide requirement that every company sell Medigap to people under 65.",
        "detail": "The NAIC chart notes that some insurers still offer under 65 coverage, and that the Alaska Comprehensive Health Insurance Association can offer a Medicare carveout for some people under 65. Those options are company and program specific. This site does not list them as a quote.",
    },
    "arizona": {
        "kind": "federal_only",
        "under65": "no",
        "summary": "Arizona has no Medigap birthday rule on the NAIC chart dated 11 May 2026, and no statewide under 65 sale requirement on that chart.",
        "detail": "The federal six month Medigap open enrollment window still applies when you are 65 or older and enrolled in Part B. Later switches usually involve medical underwriting unless a federal guaranteed issue right applies.",
    },
    "arkansas": {
        "kind": "federal_only",
        "under65": "limited",
        "summary": "Arkansas has no Medigap birthday rule on the NAIC chart dated 11 May 2026. The chart says coverage for disabled individuals under 65 is available.",
        "detail": "Use the federal six month Medigap window at 65 and Part B as the starting point. For disability eligibility under 65, ask SHIIP which letters companies must offer. This page does not name companies.",
    },
    "california": {
        "kind": "birthday",
        "under65": "limited",
        "summary": "California has a Medigap birthday rule. Insurance Code section 10192.11 gives someone who already has a Medicare supplement policy at least 60 days, starting on the birthday, to buy another policy with equal or lesser benefits without health underwriting.",
        "detail": "The issuer must send notice at least 30 days and no more than 60 days before the window. The birthday window is not a pass to move to a richer letter. People under 65 have open enrollment rights excluding ESRD on the NAIC chart. See the detailed California note below.",
        "primary": ("California Insurance Code section 10192.11", "https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=INS&sectionNum=10192.11"),
    },
    "colorado": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Colorado has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Companies must offer Medigap to people under 65.",
        "detail": "The federal six month window at 65 and Part B remains the main guaranteed issue period for most shoppers. Outside that window, ask SHIP whether a federal guaranteed issue right or company practice applies before you drop a policy.",
    },
    "connecticut": {
        "kind": "federal_only",
        "under65": "limited",
        "summary": "Connecticut has no birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage on that chart is limited to people who are disabled.",
        "detail": "Connecticut has additional Medigap consumer rules beyond the federal baseline. Confirm the current switch rights with the state insurance department or with ConnSHIP before you change policies.",
    },
    "delaware": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Delaware's Medigap birthday rule took effect 1 Jan 2026. The NAIC chart and the Delaware Insurance Commissioner describe a window that starts 30 days before the birthday and continues for at least 30 days after.",
        "detail": "During that window, a person who already has a Delaware Medigap policy may switch to another policy with the same or lesser benefits on a guaranteed issue basis, without medical underwriting. Companies must notify eligible policyholders 30 to 60 days before the birthday. See the state news release for residency details.",
        "primary": ("Delaware birthday rule reminder, Insurance Commissioner (13 May 2026)", "https://news.delaware.gov/2026/05/13/delawares-medicare-birthday-rule-and-new-enrollment-protections-now-in-effect/"),
    },
    "district-of-columbia": {
        "kind": "federal_only",
        "under65": "no",
        "summary": "The District of Columbia has no Medigap birthday rule on the NAIC chart dated 11 May 2026, and no under 65 sale requirement on that chart.",
        "detail": "Use the federal six month Medigap open enrollment window and federal guaranteed issue rights. The D.C. counseling program can confirm whether a company will sell outside those windows.",
    },
    "florida": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Florida has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Florida does require companies that sell Medigap to offer it to people under 65, and it requires issue age pricing.",
        "detail": "Florida's own Medigap open enrollment and issue age rules are summarized in the detailed Florida note below. Attained age rate increases on every birthday are not how Florida prices these policies.",
        "primary": ("Medicare Supplement Insurance Overview, Florida Department of Financial Services", "https://www.myfloridacfo.com/division/consumers/understanding-insurance/medicare-supplement-insurance-overview"),
    },
    "georgia": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Georgia has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Companies must offer Medigap to people under 65.",
        "detail": "Start with the federal six month Medigap window at 65 and Part B. Outside that window, medical underwriting is common unless a federal guaranteed issue right applies.",
    },
    "hawaii": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Hawaii has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 Medigap coverage has been required for many years.",
        "detail": "The federal six month Medigap window still matters. The NAIC chart says birthday rule legislation was not under consideration when that chart was updated.",
    },
    "idaho": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Idaho has a Medigap birthday rule. The NAIC chart says you get 63 days from your birthday to change to another Medigap plan with the same or a lower level of benefits, including a change of insurance carriers.",
        "detail": "The Idaho Department of Insurance SHIBA pages describe the recent Medicare supplement law changes. The birthday window is for people who already have Medigap. It is not the fall Advantage and Part D open enrollment.",
        "primary": ("Idaho DOI, recent changes to Medicare supplement law", "https://doi.idaho.gov/shiba/new-to-medicare/medicare-supplement-medigap/recent-changes-to-medicare-supplement-law-and-rules/"),
    },
    "illinois": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Illinois has a Medigap birthday rule. The NAIC chart says you get 45 days from your birthday to change to another Medigap plan with equal or lesser benefits, limited to your current insurance carrier or an affiliate, and limited to ages 65 through 75.",
        "detail": "Affiliate switches were added by 2024 legislation. Read the age limit twice: the birthday right on the NAIC chart is not open ended for every age. Confirm the current text with SHIP or the Illinois Department of Insurance before you rely on it.",
    },
    "indiana": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Indiana's Medigap birthday rule took effect 1 Jan 2026. The NAIC chart says enrollees can switch to any other insurer's version of the policy they already have during the birthday window.",
        "detail": "That means a Plan G to Plan G move, for example, without medical underwriting. It is not a right to jump to a richer letter. Ask Indiana SHIP for the exact window length on your application.",
    },
    "iowa": {
        "kind": "federal_only",
        "under65": "limited",
        "summary": "Iowa has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 options are limited on that chart.",
        "detail": "The NAIC chart notes birthday rule bills have been proposed in past sessions and were not passed. Use the federal six month Medigap window and ask SHIIP before you switch later.",
    },
    "kansas": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Kansas has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage is required.",
        "detail": "The federal Medigap open enrollment window remains the main no underwriting period for most people at 65. SHICK can walk through later options.",
    },
    "kentucky": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Kentucky has a Medigap birthday rule effective 1 Jan 2024. The NAIC chart says an enrollee may switch to another insurer's matching Medigap policy within 60 days of the birthday.",
        "detail": "The chart describes a plan for plan change with a different company. It is not a free upgrade to a richer letter. Confirm the current statute with Kentucky SHIP.",
    },
    "louisiana": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Louisiana has a Medigap birthday rule. The NAIC chart says you get 63 days from your birthday to select a different Medigap plan with equal or lesser benefits, limited to your current insurance carrier or its affiliates.",
        "detail": "Affiliate access was expanded by 2023 legislation on the NAIC chart. Switching to an unrelated company is not what that birthday right describes.",
    },
    "maine": {
        "kind": "continuous",
        "under65": "yes",
        "summary": "Maine does not use a short birthday window. The NAIC chart says a person may switch to a Medigap policy with equal or lesser benefits at any time if coverage has been continuous with a gap of no more than 90 days since Medigap open enrollment into Part B.",
        "detail": "That continuous switch right is broader than the federal six month window. It still limits the move to equal or lesser benefits. Maine SHIP can check whether your gap history qualifies.",
    },
    "maryland": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Maryland has a Medigap birthday rule. The Maryland Insurance Administration says the yearly open enrollment includes the birthday and the 30 days after it, for policies issued in Maryland.",
        "detail": "During that window you may switch to another Medigap policy with equal or lesser benefits without medical underwriting. A company may lengthen the window, but it must include the birthday and the following 30 days.",
        "primary": ("Maryland Insurance Administration, Medicare birthday rule", "https://insurance.maryland.gov/Consumer/Pages/medicare-birthday-rule.aspx"),
    },
    "massachusetts": {
        "kind": "continuous",
        "under65": "limited",
        "summary": "Massachusetts does not use the standard letter chart. Medicare.gov lists Core, Supplement 1, and Supplement 1A. The NAIC chart says carriers have elected continuous year round open enrollment with community rating for most Medicare eligibles.",
        "detail": "People under 65 who qualify only because of ESRD are treated differently on the NAIC chart. See the Medigap design note on this page and the Medicare.gov Massachusetts chart.",
    },
    "michigan": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Michigan has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage has been required since 1992 on that chart.",
        "detail": "Use the federal six month Medigap window at 65 and Part B. Later changes usually need underwriting unless a federal guaranteed issue right applies.",
    },
    "minnesota": {
        "kind": "waived_design",
        "under65": "yes",
        "summary": "Minnesota uses its own Medigap design instead of the usual letter chart. The NAIC chart dated 11 May 2026 does not list a birthday rule, and it notes legislation about an annual open enrollment beginning in fall 2026.",
        "detail": "Medicare.gov lists Basic and Extended Basic plans and Minnesota versions of some lettered plans. Confirm any new annual window with Minnesota SHIP before you treat it as in force.",
    },
    "mississippi": {
        "kind": "federal_only",
        "under65": "limited",
        "summary": "Mississippi has no Medigap birthday rule on the NAIC chart dated 11 May 2026. People under 65 who are disabled get a six month guaranteed issue window on that chart.",
        "detail": "Outside open enrollment and federal guaranteed issue rights, the chart says residents generally face medical underwriting to change Medigap plans.",
    },
    "missouri": {
        "kind": "anniversary",
        "under65": "limited",
        "summary": "Missouri uses an anniversary rule rather than a birthday rule. The NAIC chart cites regulation 20 CSR 400-3.650 and a June 1999 effective date for a yearly switch window tied to the policy anniversary.",
        "detail": "Under 65 coverage on the chart is limited to disabled individuals. Ask Missouri SHIP for the exact anniversary window on your policy before you cancel anything.",
    },
    "montana": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Montana has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage is required.",
        "detail": "The federal six month Medigap window remains the main no underwriting period for most people at 65.",
    },
    "nebraska": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Nebraska has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage is required.",
        "detail": "Start with federal Medigap open enrollment. Later switches usually involve underwriting unless a federal guaranteed issue right applies.",
    },
    "nevada": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Nevada has a Medigap birthday rule. The NAIC chart says you get 60 days from the first day of your birth month to change to another Medigap plan with the same or a lower level of benefits, including a change of carriers.",
        "detail": "Under 65 coverage expanded on the chart with a 1 Oct 2025 note. The birthday window is separate from the fall Advantage and Part D open enrollment.",
    },
    "new-hampshire": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "New Hampshire has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage is required.",
        "detail": "The chart notes that birthday rule bills have been raised and not passed. It also notes a premium rule when a disabled member turns 65. Ask SHIP for the current rate rule on a live application.",
    },
    "new-jersey": {
        "kind": "federal_only",
        "under65": "limited",
        "summary": "New Jersey has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Companies must offer at least under 65 rates for Plan D for the disabled, at or below the age 65 rate on that chart.",
        "detail": "Use the federal six month Medigap window for the broader letter set at 65. SHIP can explain which letters are for sale under 65.",
    },
    "new-mexico": {
        "kind": "birthday",
        "under65": "no",
        "summary": "New Mexico's Medigap birthday rule takes effect 1 Jan 2027 on the NAIC chart. For at least 60 days beginning on the policyholder's birthday month, a policyholder may switch to a plan of equal or less value and may change carriers.",
        "detail": "There is no statewide under 65 sale requirement on that chart. Until 1 Jan 2027, treat Medigap timing as the federal rules unless a company offers more on its own.",
    },
    "new-york": {
        "kind": "continuous",
        "under65": "yes",
        "summary": "New York has continuous Medigap open enrollment and community rating. The NAIC chart lists no birthday rule because applications stay open all year.",
        "detail": "An insurer that sells Medigap must accept a Medicare enrollee's application throughout the year and may not deny or price it from health status. See the detailed New York note below.",
        "primary": ("Protections for Medicare Beneficiaries Residing in New York, DFS", "https://www.dfs.ny.gov/consumers/health_insurance/information_for_medicare_beneficiaries"),
    },
    "north-carolina": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "North Carolina has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage has been required since 1998 on that chart.",
        "detail": "Use the federal six month Medigap window at 65 and Part B. SHIIP can help with later underwriting questions.",
    },
    "north-dakota": {
        "kind": "federal_only",
        "under65": "no",
        "summary": "North Dakota has no Medigap birthday rule and no under 65 sale requirement on the NAIC chart dated 11 May 2026.",
        "detail": "The federal six month Medigap window and federal guaranteed issue rights are the starting point. Ask SHIC before you assume a company will sell outside those windows.",
    },
    "ohio": {
        "kind": "federal_only",
        "under65": "no",
        "summary": "Ohio has no Medigap birthday rule on the NAIC chart dated 11 May 2026. The chart says no companies were currently selling to the under 65 population when it was updated.",
        "detail": "That under 65 note can change. Confirm with OSHIIP. At 65, the federal six month Medigap window still applies.",
    },
    "oklahoma": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Oklahoma has a Medigap birthday rule. The Oklahoma Insurance Department says issuers must offer at least a 60 day open enrollment beginning on the policyholder's birthday to switch to a different Medigap policy of equal or lesser benefits with the same or a different carrier, if coverage gaps stay within the rule.",
        "detail": "OID describes the birthday window as the minimum way to meet a broader continuous coverage switch standard with a gap of no more than 90 days. Read the OID FAQ before you cancel a policy.",
        "primary": ("Oklahoma Insurance Department, Medicare Supplement open enrollment FAQs", "https://www.oid.ok.gov/medicare-supplement-open-enrollment-faqs/"),
    },
    "oregon": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Oregon has a Medigap birthday rule. The NAIC chart says the window begins 30 days before the birthday and continues for 30 days after, to change to another Medigap plan with the same or a lower level of benefits, including a change of carriers.",
        "detail": "The rule was amended 1 Jan 2023 on that chart. It is for people who already have Medigap, not a new first time purchase right.",
    },
    "pennsylvania": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Pennsylvania has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage is required, and the chart notes open enrollment rights for people eligible by age or by disability or ESRD.",
        "detail": "Use the federal six month Medigap window and ask PA MEDI about any state specific open enrollment details on a live application.",
    },
    "rhode-island": {
        "kind": "aep_switch",
        "under65": "yes",
        "summary": "Rhode Island lets Medigap enrollees switch during the Medicare Annual Enrollment Period. The NAIC chart says people with continuous Medigap or Medicare Advantage coverage (gap no longer than 90 days) may switch to any available Medicare supplement plan without medical underwriting for a 1 January effective date.",
        "detail": "That is a fall calendar right, not a birthday window. It still depends on continuous coverage. Confirm with Rhode Island SHIP before you drop a policy mid year.",
    },
    "south-carolina": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "South Carolina has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage is required.",
        "detail": "The federal six month Medigap window remains the main no underwriting period for most people at 65.",
    },
    "south-dakota": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "South Dakota has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage is required.",
        "detail": "The chart notes a 2024 birthday rule bill that was pulled after discussion. Treat timing as the federal rules unless SHIINE confirms a newer state right.",
    },
    "tennessee": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Tennessee has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage is required.",
        "detail": "Use the federal six month Medigap window at 65 and Part B. Later switches usually need underwriting unless a federal guaranteed issue right applies.",
    },
    "texas": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Texas has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 rules are detailed, including extra protections for ALS and ESRD noted on the chart for 1 June 2025.",
        "detail": "Texas gives one six month Medigap open enrollment when Part B starts, with separate under 65 paths. See the detailed Texas note below.",
        "primary": ("Medicare supplement insurance guide, Texas Department of Insurance", "https://www.tdi.texas.gov/pubs/consumer/medsup.html"),
    },
    "utah": {
        "kind": "birthday",
        "under65": "no",
        "summary": "Utah enacted a Medigap birthday style window in 2025 on the NAIC chart. Enrollees get 60 days each year to switch to a plan of equal or lesser benefits without medical underwriting, but only with the current insurer.",
        "detail": "That is narrower than states that allow a carrier change. There is no under 65 sale requirement on the chart. Confirm the effective date and carrier limit with Utah SHIP.",
    },
    "vermont": {
        "kind": "federal_only",
        "under65": "yes",
        "summary": "Vermont has no Medigap birthday rule on the NAIC chart dated 11 May 2026. Under 65 coverage has been required since 1998 on that chart.",
        "detail": "The chart says Vermont studied a birthday rule and did not implement it over rate concerns. Use the federal Medigap window.",
    },
    "virginia": {
        "kind": "birthday",
        "under65": "yes",
        "summary": "Virginia has a Medigap birthday rule. The NAIC chart cites legislation creating an annual window so enrollees can switch to any insurer's version of the policy they already have without medical underwriting.",
        "detail": "A Plan G to Plan G move across companies is the example on the chart. Under 65 Medigap rules are in Virginia Code section 38.2-3610 on that chart. Confirm the window dates with VICAP.",
    },
    "washington": {
        "kind": "continuous",
        "under65": "no",
        "summary": "Washington does not use a birthday window. The Washington Office of the Insurance Commissioner says that if you already have Medigap Plan B through N, you can switch at any time to another Plan B through N without a health questionnaire, and Plan A can switch to another Plan A.",
        "detail": "There is no under 65 sale requirement on the NAIC chart. Switching into Medigap from another type of coverage can still involve underwriting. Read the OIC Medigap page for the current wording.",
        "primary": ("Washington OIC, Medigap plan coverage and costs", "https://www.insurance.wa.gov/insurance-resources/medicare/health-and-drug-plans/medigap-medicare-supplement-plan-coverage-and-costs"),
    },
    "west-virginia": {
        "kind": "birthday",
        "under65": "no",
        "summary": "West Virginia has a Medigap birthday style window effective 11 June 2026 on the NAIC chart. The window is 60 days starting with the first of the birthday month, available every two years with continuous coverage.",
        "detail": "The chart says you must stay with the same company or affiliate unless the lesser plan is not offered. There is no under 65 sale requirement on that chart.",
    },
    "wisconsin": {
        "kind": "waived_design",
        "under65": "yes",
        "summary": "Wisconsin is a waived Medigap state. Medicare.gov describes one base Medigap plan with optional riders instead of the usual letter chart. The NAIC chart lists no birthday rule.",
        "detail": "Ask Wisconsin SHIP which riders a company sells. Rider availability is company specific and is not printed here as a quote.",
    },
    "wyoming": {
        "kind": "birthday",
        "under65": "no",
        "summary": "Wyoming has a Medigap birthday rule. The NAIC chart says enrollees can switch to any available Medigap plan with the same or lesser benefits without underwriting for 63 days beginning on the birthday.",
        "detail": "There is no under 65 sale requirement on that chart. The birthday right is for people who already have Medigap.",
    },
}


def rule_for(slug):
    return RULES[slug]
