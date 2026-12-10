# SEO log, mangeris4thepeople.com (branch site-2028)

## 2026-12-10 (sprint day 7 of 45)

Numbers (Google Search Console, URL-prefix property https://mangeris4thepeople.com/, data through Dec 7):
- Last 7 days: 3 clicks, 107 impressions, CTR 2.8%, average position 9.2.
- Last 28 days: 3 clicks, 241 impressions, CTR 1.2%, average position 8.7 (baseline Dec 4: 2 clicks, 163 impressions, 8.8).
- Top 7 day queries: douglas mangeris 81 impressions at 8.4; doug mangeris 5 at 6.6; douglas mangeris colorado 2 at 5.5. douglas mangeris policies had no 7 day impressions (28 days: 2 at 33.0, landing on /issues at 34.0).
- Indexing: 12 indexed, 1 not indexed (4xx). Sitemap read Dec 6, 13 URLs, success.
- Bing Webmaster Tools (default range): 1 click, 40 impressions.
- Live brand check Dec 10 for "douglas mangeris" in Doug's Chrome: Google position 16 (was 6 on Dec 6; news and directory results now fill page one); Bing position 3.
- Vercel Web Analytics Dec 3 to Dec 10: 108 pageviews; referrers include google.com 14 visitors, duckduckgo.com 7, bing.com 1.

Changes:
1. Rule fix: removed the three hyperlinks from this site to checkyourrepresentative.com (home plank 04 link, home closing call to action button, source link on /issues/your-vote-on-every-bill). Standing rule: never link CYR to M4TP or the reverse. The plank text naming the tool stays as written.
2. Titles now 60 characters or less and descriptions 110 to 155 on all 13 sitemap pages (before this change 12 of 13 pages had a title or description over those limits). New titles keep both "Doug Mangeris" and "Douglas Mangeris". /issues title now leads with "Douglas Mangeris Policies" for the query douglas mangeris policies (28 days: 33.0). /issues/your-vote-on-every-bill title no longer uses the CheckYourRepresentative name, so this page does not compete with that site's own brand search. Every description restates facts already on the page and its cited sources; no new facts.
3. Sitemap lastmod set to 2026-12-10 for the 13 changed pages; faq.html, privacy.html and llms.txt rebuilt with scripts/build_faq_privacy.py. .vercelignore keeps docs/ out of the deploy.

Next candidates:
1. /issues (152 words) and three issue pages under 250 words: add only Doug's own stated positions or primary sourced facts, after he supplies or approves them.
2. Recheck "douglas mangeris" on Google and Bing next Thursday; recheck douglas mangeris policies on /issues after recrawl.
3. Person JSON-LD sameAs to official profiles Doug confirms (for example the FEC candidate record already cited on /2028-election).
