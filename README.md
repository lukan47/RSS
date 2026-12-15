# CI Overwatch

A GitHub Actions-powered cybersecurity news aggregator. It fetches articles from the RSS feeds listed below, removes duplicates, sorts them into categories and modules, keeps every article it has ever seen, and publishes an auto-updating dashboard three times a day.

**Dashboard:** https://lukan47.github.io/RSS/
**All articles (filter and export):** https://lukan47.github.io/RSS/archive/data/explorer.html

---

## Features

- Pulls from security news, government advisories, threat intel and vendor blogs (full list below)
- Dashboard shows the last 30 days, newest first, with one row per **category** or one row per **vendor** (the *Rows by* switch) — rows are only shown when there is news
- One stored entry per article URL. Articles that cover the same story are all kept and grouped into a story (see *Stories* below); nothing is dropped for being similar
- **Categories and vendors are separate.** Every article has one category (what it is about: Vulnerabilities & Patching, Pricing & Licensing, Attacks / Breaches / Threat Intel, Business & Industry News, Policy / Legal / Compliance, Product & Roadmap) and one vendor (who it is about, if a tracked vendor is named). Both come from keyword rules on the title; see *Categories & Vendors* below
- **Trending this week** — a carousel above the rows shows the stories covered by the most distinct sources in the last 7 days, three at a time (arrows, dots, or automatic rotation that pauses on hover). *View coverage* lists every article in the story, and can export the whole story as JSON or CSV (optionally with the saved full text)
- **Same-topic grouping** — articles about the same event form a *story*. A *Group same topic* button on the dashboard shows one card per story in each row with a *+N related* badge (click it to see the whole story); turning it off shows every article. The all-articles page has a *Topics* view with search, sort (most covered / newest) and an "only topics with 2+ articles" option. Nothing is deleted — grouping only changes what is shown
- **Historical baseline** — the *Baseline* view on the all-articles page compares the last 7, 14 or 30 days with the daily average of the previous 4, 8 or 12 weeks, per category, vendor or module, and recalculates against the newest article every time the page loads. Each row shows the count, the expected count, the change, a 12-week sparkline and a status (Spike: 50%+ above baseline and 2+ standard deviations; Up: 25%+ and 1+; Down; New; Normal). Feeds that were not yet collected during the baseline period and weeks with no collection are left out, and the page says so. Click a row to see its articles; the export buttons export the table
- **Movers strip** — under the carousel, the vendors, modules and categories that rose furthest above their baseline this week (same maths as the Baseline view, computed on every run into `archive/data/movers.json`). Each chip opens the matching articles
- **Roadmap view** — on the all-articles page, *Product & Roadmap* news as a timeline per vendor, tagged Launch / Preview / General availability / Integration / Retirement from the title; filter by kind, include untracked vendors, export as JSON or CSV
- **Weekly briefing** — *Briefing .md* and *Briefing .doc* on the all-articles page build a briefing for the newest 7 days: week-on-week volume, spikes against the baseline, top stories, each category's headlines, and watchlist hits. The Word file is an HTML document saved as `.doc`; Word opens it directly
- **Saved views** — *Copy link* gives a URL that reopens the all-articles page with the same view and filters (for example `explorer.html#view=baseline&by=vendor&win=14`); *Save view* keeps named views in your browser
- **Watchlist** — vendors and keywords in `watchlist.json` get a star on matching cards, a *Watchlist* filter on the dashboard and the all-articles page, a section in the briefing, and an alert in the e-mail (see below)
- **Source health** — `archive/data/sources.html` lists every feed with its latest fetch result, failures in a row, latest article and 7 / 30-day counts, and flags feeds that are Failing, Stale (no new article for 14 days) or Retired
- **Module tagging** — each article is tagged with one or more security module types by keyword rules (no AI), shown on cards and usable as a filter
- **Professional Services (PS)** — a module (not a category: an article can be *Business & Industry News* and also about professional services). It is tagged on terms such as *professional services*, *services retainer*, *incident response retainer*, *service units*, *services credits*, *partner delivery program*, *partner-led*, *guided onboarding* and *health check*. The weaker terms (*partner-led*, *guided onboarding*, *quick start*, *health check*) only count when the article names one of the PS watch-list companies (`PS_VENDORS` in the script: LevelBlue, Optiv, GuidePoint Security, WWT, Accenture, Deloitte, PwC, EY, KPMG, McKinsey, BCG Platinion, NCC Group, Kudelski Security, Booz Allen Hamilton, Echelon Cyber, Macnica and the product vendors with partner services programs). Broad corporate feeds (McKinsey Insights, IBM Newsroom) are filtered to security items by `FEED_FILTERS`
- **Google News searches** — for the Professional Services companies that publish no usable feed (Optiv, WWT, Trellix, SonicWall, Accenture, Deloitte, PwC, EY, KPMG, BCG Platinion, Booz Allen, Kudelski Security, NCC Group) the script reads a Google News search for the company, newest 25 items per search. These are not official feeds: the headline's "- Publisher" suffix is removed, the link is Google's redirect (so no full text is fetched), and they are left out of the *Trending* carousel because they repeat articles other feeds already carry
- **All-articles page** — every article ever collected, newest first, filterable by period, category, vendor, module, source, evidence and text; exports the filtered list as JSON, CSV or Markdown
- **Cards or Table layout** — the dashboard and the all-articles page can show articles as cards (grouped by day) or as a table with one row per article (date, source, article, category, vendor, modules). The choice is remembered in your browser and can be set in a link with `layout=table`
- **Left menu** — every page has the same menu: Dashboard, All articles, Source health and Vendors to watch, plus the theme switch
- **Dark and Daylight themes** — the button at the bottom of the left menu switches between the dark theme (default) and a light *Daylight* theme on every page. The choice is remembered in your browser (`ciTheme`) and applied before the page paints, so there is no flash
- **Vendors to watch** — `archive/data/vendors.html` lists companies that article titles show raising money, coming out of stealth, being acquired or launching products but that are not in the tracked-vendor list yet, ranked by signal strength and number of articles (data in `archive/data/vendor_candidates.json`, rebuilt every run). *Copy VENDORS entry* puts a ready-made `"Name": ["name"],` line on the clipboard to paste into `VENDORS` in the script; nothing is saved by the button
- **Evidence badges** — small labels under each article that say where the record came from and how much of it was captured (see *Evidence badges* below). They are not a verdict on whether the article is true
- **Details popup** — a *Details* button on every card opens the article's details with an *Open article* button and a one-article JSON/CSV export. All of an article's tags are shown as chips: its category, its vendor, every module, and *Podcast* / *Transcript available* where they apply
- **Podcasts** — episodes carry a microphone icon on cards and a *Podcast* tag, can be filtered on the all-articles page (*Type*), and have a `podcast` field in JSON exports and a `Type` column in CSV exports. Where a transcript is published (feed transcript tag, or the show's own transcript page: SANS Stormcast, CyberWire, Security Now, Smashing Security), it is saved as the episode's text and the card's summary snippet and module tags are taken from it
- **Exports are generated in the browser** when you click a button in the popup or on the all-articles page; nothing is saved per click (the `archive/exports/` files are written on every scheduled run)
- **Markdown export** — *MD* on the all-articles page downloads the filtered list grouped by category. By default each article has a heading, its date · source · vendor, an evidence line, the summary and the saved full text; tick *Compact .md (no full text)* for one short line per article, which uses far fewer tokens when pasting into an LLM. The scheduled run also writes `archive/exports/digest.md` and one `digest__category__*.md` per category
- **Full article text** is saved for export only (never shown on the dashboard) and can be included in any export. Only real web pages are saved: video, audio, image, PDF and zip responses and anything that decodes as binary are rejected ("not a web page"), and article summaries are stored as plain text
- Search box (press `/`), category, vendor and module filters and a history dropdown of previous digests (last 30 runs)
- Updates automatically three times a day, at about **6 AM, 2 PM and 10 PM PHT**, via GitHub Actions
- Email notification via Gmail on each update

## Watchlist and e-mail alert

`watchlist.json` (repository root) lists what to watch:

```json
{ "vendors": ["Trend Micro", "CrowdStrike"], "keywords": ["vision one", "~kev"] }
```

Vendors must be spelled as in the tracked-vendor list below. Keywords match the article title; a keyword starting with `~` only matches as a whole word. Edit the file on GitHub; the next run picks it up.

Each run also writes `WATCHLIST_FOUND`, `WATCHLIST_COUNT`, `WATCHLIST_TEXT` and `WATCHLIST_HTML` (matches from the last 9 hours) to the workflow environment. To put them in the e-mail, edit `.github/workflows/notify.yml` on GitHub (the push token cannot change workflow files) and add to the *Send Gmail notification* step:

```yaml
          subject: "Cybersecurity Digest — ${{ env.TODAY }} (${{ env.WATCHLIST_COUNT }} watchlist)"
          body: |
            Your cybersecurity digest has been updated.
            View it here: https://lukan47.github.io/RSS/
            Watchlist matches: ${{ env.WATCHLIST_TEXT }}
          html_body: |
            <p style="font-family:Arial,sans-serif;font-size:15px;">Your cybersecurity digest has been updated.</p>
            <p style="font-family:Arial,sans-serif;font-size:15px;"><b>Watchlist matches (${{ env.WATCHLIST_COUNT }}):</b></p>
            ${{ env.WATCHLIST_HTML }}
```

(Keep the existing *View Digest* button in `html_body`.)

---

## How the data is stored

| Path | Contents |
|---|---|
| `index.html` | The current dashboard (last 30 days) |
| `archive/<date>.html` | A snapshot of each past dashboard |
| `archive/data/articles.json` | Every article ever collected: ID, story ID, title, link, source, date, category, vendor, modules, summary, `podcast` / `transcript` flags, and the evidence fields `tx` (text status), `st` (source type) and `ns` (number of sources in the story) |
| `archive/data/fulltext/YYYY-MM.json` | Saved article text, one file per month, keyed by article ID |
| `archive/data/explorer.html` | The all-articles page (built from `explorer_template.html`) |
| `archive/data/sources.html`, `source_health.json` | The source-health page (from `sources_template.html`) and its data |
| `archive/data/movers.json` | The groups shown in the dashboard's movers strip |
| `archive/data/vendors.html`, `vendor_candidates.json` | The Vendors to watch page (from `vendors_template.html`) and its data |
| `watchlist.json` | Vendors and keywords to watch (edited by hand) |
| `archive/exports/` | `digest.json` / `digest.csv` / `digest.md` (last 30 days), one JSON/CSV pair per category (`digest__category__*`) and per vendor (`digest__vendor__*`), and one Markdown file per category |

**Article IDs.** Every article has a stable 12-character ID (the first 12 hex characters of a SHA-256 of its cleaned-up URL: no scheme, `www.`, `#fragment`, `utm_*`/`fbclid`/`gclid` tracking parameters or trailing slash). The same URL always produces the same ID, so nothing has to be stored to keep IDs stable. The ID is the first field in every JSON export and the first column in every CSV export. The Details popup shows it and has a *Copy link* button; opening `archive/data/explorer.html#<id>` jumps straight to that article, and the all-articles search also matches IDs. If a publisher moves an article to a different URL it is treated as a new article.

**Stories.** Every article also carries a `story` ID (the ID of the story's earliest article); it is the second field/column in exports. Two articles join the same story when they were published within 7 days of each other and share a CVE ID, a coined name (e.g. `PHP2Shell`, `FortiBleed`), or enough distinctive title words. Podcasts, weekly roundups and templated advisory feeds (Exploit-DB, CISA, ZDI) only join a story through a shared CVE ID, and a gap of more than 4 days starts a new story. The trending score is 2 per distinct source, +3 if the coverage mentions active exploitation or a zero-day, +2 if the newest article is under 48 hours old (+1 under 96 hours), and a small bonus per article; a story needs at least 3 sources in the last 7 days to qualify. The rules are in `assign_stories` and `trending_stories` in `daily_cybersecurity_digest.py`.

**Evidence badges.** Computed on every run from data the script already has; nothing is looked up online.

| Badge | Meaning | How it is decided |
|---|---|---|
| First-party / Press / Aggregator | Who published the record | A feed listed in `FIRST_PARTY_FEEDS` (vendor newsrooms, government advisories, original research) is first-party; every `Google News: …` feed is an aggregator; any other feed is press. Edit the list in the script to reclassify a feed |
| *N sources* / Single source / Aggregator only | How many different feeds cover the story | Distinct feeds in the article's story, not counting Google News searches. 2 or more shows as *N sources*; *Aggregator only* means the only coverage is a Google News result. *Single source* is shown as a plain label because most stories are covered by one feed |
| Full text saved / Excerpt only / No text saved | How much of the article was captured | From how the saved text was obtained: a page, browser, feed or transcript copy is full; a feed excerpt or backup import is partial; nothing saved is none |

The *Evidence* filter on the all-articles page (`evidence=` in a link) offers *First-party source*, *2+ sources*, *Single source*, *Needs checking* (single source and not full text) and *Excerpt only or no text*. The same three labels appear in the Details popup, in the JSON (`source_type`, `sources_in_story`, `text_status`), CSV (three columns at the end), Markdown (a suffix such as `first-party · 2 sources · full text` plus a legend line) and weekly briefing exports. A badge says how well an item is documented, not whether it is accurate: a first-party press release can still be marketing, and a story many feeds repeat can still be wrong.

`articles.json` was first built from the archived dashboards, so history starts at the oldest snapshot and has gaps where no snapshot exists. Article text is downloaded from each article page (or taken from the feed when it carries the full article); sites that block automated requests will have no saved text.

---

<!-- feeds:start -->
## RSS Feeds (131)

### General security news (18)

| # | Source | Feed URL |
|---|---|---|
| 1 | Krebs on Security | https://krebsonsecurity.com/feed/ |
| 2 | The Hacker News | https://feeds.feedburner.com/TheHackersNews |
| 3 | Bleeping Computer | https://www.bleepingcomputer.com/feed/ |
| 4 | SANS ISC | https://isc.sans.edu/rssfeed_full.xml |
| 5 | SecurityWeek | https://feeds.feedburner.com/securityweek |
| 6 | Dark Reading | https://www.darkreading.com/rss.xml |
| 7 | Schneier on Security | https://www.schneier.com/feed/atom/ |
| 8 | Wired Security | https://www.wired.com/feed/category/security/latest/rss |
| 9 | Ars Technica Security | https://arstechnica.com/tag/security/feed/ |
| 10 | Troy Hunt | https://feeds.feedburner.com/TroyHunt |
| 11 | Infosecurity Magazine | https://www.infosecurity-magazine.com/rss/news/ |
| 12 | Help Net Security | https://www.helpnetsecurity.com/feed/ |
| 13 | SC Magazine | https://www.scmagazine.com/feed |
| 14 | Graham Cluley | https://grahamcluley.com/feed/ |
| 15 | The CyberWire | https://thecyberwire.com/feeds/rss.xml |
| 16 | Security Affairs | https://securityaffairs.com/feed |
| 17 | CSO Online | https://www.csoonline.com/feed/ |
| 18 | Risky Business News | https://risky.biz/feeds/risky-business-news/ |

### Government / advisories (5)

| # | Source | Feed URL |
|---|---|---|
| 19 | CISA Advisories | https://www.cisa.gov/cybersecurity-advisories/all.xml |
| 20 | NCSC UK | https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml |
| 21 | CIRCL KEV (exploited CVEs) | https://vulnerability.circl.lu/known-exploited-vulnerabilities.rss |
| 22 | Australian ACSC | https://www.cyber.gov.au/rss.xml |
| 23 | The DFIR Report | https://thedfirreport.com/feed/ |

### Threat intelligence (10)

| # | Source | Feed URL |
|---|---|---|
| 24 | Talos Intelligence | https://blog.talosintelligence.com/rss/ |
| 25 | Google Project Zero | https://googleprojectzero.blogspot.com/feeds/posts/default |
| 26 | Exploit-DB | https://www.exploit-db.com/rss.xml |
| 27 | Google Threat Intel (Mandiant) | https://cloudblog.withgoogle.com/topics/threat-intelligence/rss/ |
| 28 | Recorded Future | https://www.recordedfuture.com/feed |
| 29 | Check Point Research | https://research.checkpoint.com/feed/ |
| 30 | Cyble | https://cyble.com/blog/feed/ |
| 31 | VirusTotal Blog | https://blog.virustotal.com/feeds/posts/default |
| 32 | Zero Day Initiative Blog | https://www.zerodayinitiative.com/blog/?format=rss |
| 33 | ZDI Published Advisories | https://www.zerodayinitiative.com/rss/published/ |

### Vendor blogs (65)

| # | Source | Feed URL |
|---|---|---|
| 34 | Trend Micro Research | https://feeds.feedburner.com/TrendMicroResearch |
| 35 | CrowdStrike Blog | https://www.crowdstrike.com/blog/feed/ |
| 36 | Palo Alto Unit 42 | https://unit42.paloaltonetworks.com/feed/ |
| 37 | Fortinet Threat Research | https://feeds.fortinet.com/fortinet/blog/threat-research |
| 38 | Microsoft Security Blog | https://www.microsoft.com/en-us/security/blog/feed/ |
| 39 | SentinelOne Blog | https://www.sentinelone.com/blog/feed/ |
| 40 | Rapid7 Blog | https://blog.rapid7.com/rss/ |
| 41 | Tenable Blog | https://www.tenable.com/blog/feed |
| 42 | Qualys Blog | https://blog.qualys.com/feed |
| 43 | Zscaler ThreatLabz | https://www.zscaler.com/blogs/feeds/security-research |
| 44 | Kaspersky Blog | https://www.kaspersky.com/blog/feed/ |
| 45 | Securelist (Kaspersky) | https://securelist.com/feed/ |
| 46 | ESET WeLiveSecurity | https://feeds.feedburner.com/eset/blog |
| 47 | SentinelLabs | https://www.sentinelone.com/labs/feed/ |
| 48 | Check Point Blog | https://blog.checkpoint.com/feed/ |
| 49 | Bitdefender Business Insights | https://businessinsights.bitdefender.com/rss.xml |
| 50 | Trend Micro SimplySecurity | https://feeds.feedburner.com/TrendMicroSimplySecurity |
| 51 | CrowdStrike IR News | https://ir.crowdstrike.com/rss/news-releases.xml |
| 52 | Fortinet IR News | https://investor.fortinet.com/rss/news-releases.xml |
| 53 | Palo Alto IR News | https://investors.paloaltonetworks.com/rss/news-releases.xml |
| 54 | Qualys IR News | https://investor.qualys.com/rss/news-releases.xml |
| 55 | Cybereason Blog | https://www.cybereason.com/blog/rss.xml |
| 56 | Falco / Sysdig Blog | https://sysdig.com/feed/ |
| 57 | Wiz Blog | https://www.wiz.io/feed/rss.xml |
| 58 | Orca Security Blog | https://orca.security/resources/blog/feed/ |
| 59 | Darktrace Blog | https://www.darktrace.com/blog/rss.xml |
| 60 | Vectra AI Blog | https://www.vectra.ai/blog/rss.xml |
| 61 | Proofpoint Blog | https://www.proofpoint.com/us/rss.xml |
| 62 | Broadcom/Symantec Blog | https://symantec-enterprise-blogs.security.com/blogs/rss/v1/blogs/rss.xml/221 |
| 63 | The Register Security | https://www.theregister.com/security/headlines.atom |
| 64 | Databreaches.net | https://www.databreaches.net/feed/ |
| 65 | This Week in 4n6 | https://thisweekin4n6.com/feed/atom/ |
| 66 | Okta Blog | https://sec.okta.com/rss.xml |
| 67 | CyberArk Blog | https://www.cyberark.com/feed/ |
| 68 | Elastic Security Labs | https://www.elastic.co/security-labs/rss/feed.xml |
| 69 | Rubrik Blog | https://www.rubrik.com/blog/feed/ |
| 70 | Arctic Wolf Blog | https://arcticwolf.com/resources/category/blog/feed/ |
| 71 | Huntress Blog | https://www.huntress.com/blog/rss.xml |
| 72 | Aqua Security Blog | https://www.aquasec.com/feed/ |
| 73 | Snyk Blog | https://snyk.io/blog/feed/ |
| 74 | BeyondTrust Blog | https://www.beyondtrust.com/blog/rss.xml |
| 75 | Delinea Blog | https://delinea.com/blog/rss.xml |
| 76 | Trend Micro Newsroom | https://newsroom.trendmicro.com/news-releases?pagetemplate=rss |
| 77 | Malwarebytes Labs | https://www.malwarebytes.com/blog/feed/index.xml |
| 78 | AWS Security Blog | https://aws.amazon.com/blogs/security/feed/ |
| 79 | Cloudflare Security | https://blog.cloudflare.com/tag/security/rss/ |
| 80 | Datadog Security Labs | https://securitylabs.datadoghq.com/rss/feed.xml |
| 81 | GitHub Security Blog | https://github.blog/security/feed/ |
| 82 | Socket | https://socket.dev/api/blog/feed.atom |
| 83 | JFrog Blog | https://jfrog.com/blog/feed/ |
| 84 | Sonatype Blog | https://www.sonatype.com/blog/rss.xml |
| 85 | Varonis Blog | https://www.varonis.com/blog/rss.xml |
| 86 | Silverfort Blog | https://www.silverfort.com/blog/feed/ |
| 87 | KnowBe4 Blog | https://blog.knowbe4.com/rss.xml |
| 88 | Cofense Blog | https://cofense.com/feed/ |
| 89 | Cato Networks Blog | https://www.catonetworks.com/blog/feed/ |
| 90 | Sophos Blogs | https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242 |
| 91 | Fortinet Blog | https://feeds.fortinet.com/fortinet/blogs |
| 92 | Cisco Newsroom | https://newsroom.cisco.com/c/services/i/servlets/newsroom/rssfeed.json |
| 93 | Cloudflare Blog | https://blog.cloudflare.com/rss/ |
| 94 | Tenable Cyber Exposure Alerts | https://www.tenable.com/blog/cyber-exposure-alerts/feed |
| 95 | Tenable in the News | https://www.tenable.com/media/in-the-news/feed |
| 96 | Tenable Product Security Advisories | https://www.tenable.com/security/feed |
| 97 | Trend Micro Media Coverage | https://newsroom.trendmicro.com/media-coverage?pagetemplate=rss |
| 98 | Microsoft Official Blog | https://blogs.microsoft.com/feed/ |

### Professional services vendors (7)

| # | Source | Feed URL |
|---|---|---|
| 99 | LevelBlue Blog | https://www.levelblue.com/blogs/levelblue-blog/rss.xml |
| 100 | GuidePoint Security Blog | https://www.guidepointsecurity.com/blog/feed/ |
| 101 | GuidePoint Security Newsroom | https://www.guidepointsecurity.com/newsroom/feed/ |
| 102 | IBM Newsroom | https://newsroom.ibm.com/announcements?pagetemplate=rss |
| 103 | McKinsey Insights | https://www.mckinsey.com/insights/rss |
| 104 | Macnica Security Research Blog | https://security.macnica.co.jp/atom.xml |
| 105 | Secureworks Taegis Release Notes | https://docs.taegis.secureworks.com/rss.xml |

### Google News searches (companies without a usable feed of their own (14)

| # | Source | Feed URL |
|---|---|---|
| 106 | Google News: Optiv | https://news.google.com/rss/search?q=%22Optiv%22+cybersecurity+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 107 | Google News: WWT | https://news.google.com/rss/search?q=%28%22World+Wide+Technology%22+OR+WWT%29+%28security+OR+cybersecurity%29+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 108 | Google News: Trellix | https://news.google.com/rss/search?q=Trellix+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 109 | Google News: SonicWall | https://news.google.com/rss/search?q=SonicWall+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 110 | Google News: Accenture | https://news.google.com/rss/search?q=Accenture+%28cybersecurity+OR+%22Accenture+Security%22%29+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 111 | Google News: Deloitte | https://news.google.com/rss/search?q=Deloitte+%28cybersecurity+OR+%22Deloitte+Cyber%22%29+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 112 | Google News: PwC | https://news.google.com/rss/search?q=PwC+%28cybersecurity+OR+%22cyber+security%22%29+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 113 | Google News: EY | https://news.google.com/rss/search?q=%28EY+OR+%22Ernst+%26+Young%22%29+%28cybersecurity+OR+%22cyber+security%22%29+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 114 | Google News: KPMG | https://news.google.com/rss/search?q=KPMG+%28cybersecurity+OR+%22cyber+security%22%29+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 115 | Google News: BCG Platinion | https://news.google.com/rss/search?q=%22BCG+Platinion%22+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 116 | Google News: Booz Allen Hamilton | https://news.google.com/rss/search?q=%22Booz+Allen%22+%28cyber+OR+cybersecurity%29+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 117 | Google News: Kudelski Security | https://news.google.com/rss/search?q=%22Kudelski+Security%22+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 118 | Google News: NCC Group | https://news.google.com/rss/search?q=%22NCC+Group%22+%28cybersecurity+OR+research%29+when%3A30d&hl=en-US&gl=US&ceid=US:en |
| 119 | Google News: Alert Logic | https://news.google.com/rss/search?q=%22Alert+Logic%22+when:7d&hl=en-US&gl=US&ceid=US:en |

### Olshansk rss-feeds (8)

| # | Source | Feed URL |
|---|---|---|
| 120 | Anthropic Engineering | https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_engineering.xml |
| 121 | Anthropic Frontier Red Team | https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_red.xml |
| 122 | Anthropic News | https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_news.xml |
| 123 | Anthropic Research | https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_research.xml |
| 124 | Claude Blog | https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_claude.xml |
| 125 | Cloudflare skills (commits/main) | https://github.com/cloudflare/skills/commits/main.atom |
| 126 | Ollama Blog | https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_ollama.xml |
| 127 | OpenAI Blog | https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_openai_main.xml |

### Podcasts (4)

| # | Source | Feed URL |
|---|---|---|
| 128 | CyberWire Daily | https://rss.pdrl.fm/85df76/feeds.megaphone.fm/cyberwire-daily-podcast |
| 129 | Darknet Diaries | https://feeds.megaphone.fm/darknetdiaries |
| 130 | Talos Takes | https://rss.buzzsprout.com/2018149.rss |
| 131 | Security Now | https://feeds.twit.tv/sn.xml |
<!-- feeds:end -->

---

<!-- categories:start -->
## Categories & Vendors

Every article has one **category** (what it is about) and one **vendor** (who it is about, or none). The two are independent: a CrowdStrike zero-day is *Vulnerabilities & Patching* and *CrowdStrike*. Both are decided from the title by keyword rules in `daily_cybersecurity_digest.py` (`CATEGORIES`, `VENDORS`); a keyword starting with `~` only matches as a whole word, e.g. `~armis` does not match "alarmist". The dashboard shows one row per category or per vendor (*Rows by* switch) and filters by both. Every run re-applies the current rules to the whole history.

### Categories

Priority order — the first match wins. Titles that match nothing fall back to the category of the feed they came from (`SOURCE_CATEGORY`, e.g. threat-research blogs → Attacks), then to *General Security News*.

| Priority | Category | Covers |
|---|---|---|
| 1 | Vulnerabilities & Patching | Zero-days, CVEs, PoCs, Patch Tuesday, advisories and patches |
| 2 | Business & Industry News | M&A, funding, earnings, executive changes, partnerships, analyst recognition (acquisition keywords have false-positive exclusions) |
| 3 | Policy, Legal & Compliance | Regulation, law enforcement, lawsuits and fines, privacy laws, standards and government guidance |
| 4 | Product & Roadmap | Vendor launches, new features, GA / preview / beta, integrations, roadmap and end-of-life announcements |
| 5 | Attacks, Breaches & Threat Intel | Ransomware, breaches and data leaks, cybercrime, malware analysis, threat actors and campaigns |
| 6 | General Security News | Catch-all for everything else |

### Tracked Vendors (86)

An article from a vendor's own blog or news feed that names no vendor in its title is filed under that vendor (`SOURCE_VENDOR`). Articles that name no tracked vendor show as *No Specific Vendor*.

| # | Vendor | # | Vendor |
|---|---|---|---|
| 1 | 1Password | 44 | Huntress |
| 2 | Abnormal Security | 45 | IBM Security |
| 3 | Accenture | 46 | Juniper Networks |
| 4 | Akamai Technologies | 47 | Kaspersky |
| 5 | Alert Logic | 48 | KPMG |
| 6 | Anthropic | 49 | Kudelski Security |
| 7 | Aqua Security | 50 | Lacework |
| 8 | Arctic Wolf | 51 | LevelBlue |
| 9 | Armis | 52 | Macnica |
| 10 | Automox | 53 | Mandiant |
| 11 | Barracuda | 54 | McKinsey |
| 12 | BCG Platinion | 55 | Microsoft Security |
| 13 | BeyondTrust | 56 | Mimecast |
| 14 | Bitdefender | 57 | NCC Group |
| 15 | Bitwarden | 58 | Netskope |
| 16 | Blackberry / Cylance | 59 | Nozomi Networks |
| 17 | Booz Allen Hamilton | 60 | Okta |
| 18 | Broadcom / Symantec | 61 | Optiv |
| 19 | Cato Networks | 62 | Orca Security |
| 20 | Check Point | 63 | Palo Alto Networks |
| 21 | Checkmarx | 64 | Ping Identity |
| 22 | Cisco Security | 65 | Proofpoint |
| 23 | Claroty | 66 | PwC |
| 24 | Cloudflare | 67 | Qualys |
| 25 | Cohesity | 68 | Rapid7 |
| 26 | CrowdStrike | 69 | Recorded Future |
| 27 | CyberArk | 70 | Rubrik |
| 28 | Cybereason | 71 | Secureworks |
| 29 | Darktrace | 72 | SentinelOne |
| 30 | Delinea | 73 | Snyk |
| 31 | Deloitte | 74 | SonicWall |
| 32 | Dragos | 75 | Sophos |
| 33 | Echelon Cyber | 76 | Splunk |
| 34 | Elastic Security | 77 | Tenable |
| 35 | ESET | 78 | Trellix |
| 36 | ExtraHop | 79 | TrendAI |
| 37 | EY | 80 | Varonis |
| 38 | F5 | 81 | Vectra AI |
| 39 | Falco / Sysdig | 82 | Veracode |
| 40 | Flashpoint | 83 | WithSecure |
| 41 | Forescout | 84 | Wiz |
| 42 | Fortinet | 85 | WWT |
| 43 | GuidePoint Security | 86 | Zscaler |
<!-- categories:end -->

---

## Modules

Modules describe which part of a security product an article is about. An article can belong to several. They are assigned by keyword rules in `daily_cybersecurity_digest.py` (`_MODULE_RULES`): a specific term in the title qualifies on its own, while body-only evidence needs several mentions. Articles that match nothing are **Other/General**, or **N/A** when there was no text beyond the title.

<!-- modules:start -->
### Module types

Every article is tagged with up to 4 of these (strongest first):

- AI Security
- Attack Path Prediction
- Attack Surface Discovery
- Cloud IPS
- Cloud Risk Management
- Cloud Security Posture Management
- Code Security
- Compliance Management
- Container Security
- Cyber Risk Quantification
- Data Security Posture Management
- Email and Collaboration Security
- Endpoint Security
- File Security
- Identity Security Posture Management
- Mobile Security
- Network Security
- Phishing Simulations
- Professional Services
- Server & Workload Protection
- Threat Intelligence
- Threat and Exposure Management
- Vulnerability Management
- Zero Trust Secure Access
- Other/General
- N/A
<!-- modules:end -->

---

## Keeping this README accurate

The feed, category and module sections above are generated from the script. After editing `FEEDS`, `CATEGORIES`, `VENDORS` or `MODULE_TYPES`, run:

```bash
python update_readme.py
```

---

## Setup

### GitHub Secrets required

| Secret | Description |
|---|---|
| `GMAIL_USERNAME` | Gmail address used to send notifications |
| `GMAIL_APP_PASSWORD` | 16-character Gmail App Password |

### Workflow

The workflow is defined in `.github/workflows/notify.yml` and is the only workflow in the repository. It runs three times a day, at 6:07 AM, 2:07 PM and 10:07 PM PHT (cron `7 22`, `7 6` and `7 14` in UTC; the minute avoids GitHub's busiest moment at the top of the hour), or manually via **Actions → Cybersecurity Digest → Run workflow**.

### Backfilling from a FreshRSS export

`python import_freshrss.py "<export folder>"` adds articles from a FreshRSS export (the per-feed `feed_*.json` files and the starred file) to `archive/data/articles.json`. It only imports feeds this script tracks, plus the aliases listed at the top of the file (the same publication under another feed URL), and skips anything whose URL or title is already stored. Add `--dry-run` to preview. It is safe to run again; the next scheduled run classifies and groups the new articles and fetches their text over the following runs.

### Running locally

The script uses only the Python standard library (Python 3.10+). From the repository folder:

```bash
python daily_cybersecurity_digest.py
```

Set `FULLTEXT_BUDGET_S` (seconds, default 420) to allow longer article-text downloads on a run.

### How download failures are counted

Each failed download is recorded with its reason (`archive/data/fulltext/*.json`, field `error`). Hard failures (403, empty page, SSL certificate errors) use up one of an article's 3 attempts. Temporary ones (timeouts, 5xx, rate limits) are retried after a short pause and counted separately, so a slow site does not use up an article's attempts.

A link that turns out to be a video, audio file, image, PDF or zip (or any response that decodes as binary) is recorded as `not a web page` and is not retried. Saved texts that look binary are blanked on the next run, so those articles show *No text saved* instead of garbage.

### Optional: headless-browser fallback

Some sites reject plain downloads but accept a real browser. If [Playwright](https://playwright.dev/python/) is installed, pages that fail with 401/403/406/451, an SSL certificate error or an empty page are retried once in headless Chromium. Without Playwright nothing changes.

```bash
pip install playwright
playwright install chromium
```

Set `USE_BROWSER=0` to switch it off and `BROWSER_BUDGET_S` (default 300 seconds per run) to change its time limit. It is a plain browser: it does not solve CAPTCHAs or hide that it is automated, so sites that block headless browsers stay without text. In a test it recovered CISA pages but not Dark Reading, databreaches.net, CrowdStrike investor news, Fortra or Fortinet investor news.

To use it in GitHub Actions, add these steps to `.github/workflows/notify.yml` before the step that runs the script:

```yaml
      - name: Cache Playwright browser
        uses: actions/cache@v4
        with:
          path: ~/.cache/ms-playwright
          key: playwright-chromium-${{ runner.os }}-v1

      - name: Install Playwright (optional browser fallback)
        continue-on-error: true
        run: |
          pip install playwright
          playwright install --with-deps chromium
```

### Retrying articles with missing or partial text

Each run tries to download the text of articles that have none, up to 3 attempts per article; after that an article is left alone (typically a site that blocks automated downloads). To try them all again, ignoring the attempt limit, run from a normal internet connection (a home connection is blocked less often than GitHub's servers):

```bash
python daily_cybersecurity_digest.py --retry-text
```

This only re-downloads article text — it does not fetch feeds or rebuild any page. Articles with no text go first, then ones holding only a feed excerpt or text imported from a backup. The default time limit is 30 minutes (`FULLTEXT_BUDGET_S` overrides it). Afterwards commit `archive/data/` (the article store and `fulltext/` files) and push.
