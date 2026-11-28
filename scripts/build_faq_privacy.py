"""Builds faq.html, privacy.html, and llms.txt for mangeris4thepeople.com (site-2028 branch)
from the pages already in the repo. Run from the repo root. No em or en dashes."""
import json, re, glob, html, os

SITE = "https://mangeris4thepeople.com"
tpl = open("2028-election.html", encoding="utf-8").read()

def meta(src):
    t = re.search(r"<title>(.*?)</title>", src, re.S).group(1)
    d = re.search(r'<meta name="description" content="(.*?)">', src, re.S)
    c = re.search(r'<link rel="canonical" href="(.*?)">', src)
    return html.unescape(t), html.unescape(d.group(1)) if d else "", c.group(1) if c else ""

def faqs(src):
    out = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', src, re.S):
        try:
            data = json.loads(m.group(1))
        except Exception:
            continue
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else data
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") == "FAQPage":
                for q in n.get("mainEntity", []):
                    out.append((q["name"], q["acceptedAnswer"]["text"]))
    return out

pages = ["index.html", "about.html", "issues.html", "2026-results.html", "2028-election.html"] + sorted(glob.glob("issues/*.html"))
groups = []
for p in pages:
    if not os.path.exists(p):
        continue
    src = open(p, encoding="utf-8").read()
    t, d, c = meta(src)
    f = faqs(src)
    if f:
        groups.append((c or SITE + "/" + p[:-5], t.split(" | ")[0], f))

esc = lambda s: html.escape(s, quote=True)

def build(path, title, desc, h1, main_html, ld_type):
    url = SITE + path
    s = tpl
    s = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", s, flags=re.S)
    s = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{esc(desc)}">', s, flags=re.S)
    s = re.sub(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{url}">', s)
    s = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{esc(title.split(" | ")[0])}">', s, flags=re.S)
    s = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{esc(desc)}">', s, flags=re.S)
    s = re.sub(r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{url}">', s)
    s = s.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    s = re.sub(r'<meta property="og:image" content=".*?">', f'<meta property="og:image" content="{SITE}/img/og-2028.jpg">', s)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": ld_type, "@id": url, "url": url, "name": title.split(" | ")[0], "description": desc,
         "about": {"@id": SITE + "/#doug"}, "isPartOf": {"@id": SITE + "/#website"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": h1, "item": url}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld) + "</script>", s, count=1, flags=re.S)
    s = re.sub(r"<main>.*?</main>", "<main>" + main_html + "</main>", s, flags=re.S)
    open(path.strip("/") + ".html", "w", encoding="utf-8").write(s)

# FAQ hub (source pages keep their FAQPage markup, so this is a CollectionPage)
n = sum(len(f) for _, _, f in groups)
body = "".join(
    f'<h2><a href="{u.replace(SITE, "") or "/"}">{esc(t)}</a></h2><dl class="faq">' +
    "".join(f"<dt>{esc(q)}</dt><dd>{esc(a)}</dd>" for q, a in f) + "</dl>" for u, t, f in groups)
main = ('<section class="top"><div class="wrap"><p class="eyebrow"><a href="/">Home</a></p><h1>Questions and answers</h1></div></section>'
        '<article class="wrap body"><p>' + str(n) + " answers about Doug Mangeris, the issues he runs on, the 2026 result, and the 2028 race in Colorado&#x27;s 4th Congressional District, gathered from across this site. Each heading links to the page the answers come from.</p>" + body + "</article>")
build("/faq", "Questions and Answers | Douglas Mangeris for Congress, CO-4",
      "Answers about Doug Mangeris, his platform, the 2026 result, and the 2028 race in Colorado's 4th Congressional District, gathered in one place.",
      "Questions and answers", main, "CollectionPage")

# Privacy
P = json.load(open("privacy.json"))
body = "".join(f"<h2>{esc(x['h'])}</h2>" + "".join(f"<p>{esc(p)}</p>" for p in x["p"]) for x in P["sections"])
main = ('<section class="top"><div class="wrap"><p class="eyebrow"><a href="/">Home</a></p><h1>Privacy policy</h1></div></section>'
        f'<article class="wrap body"><p>What this website collects, why, and what you can do about it. Effective {esc(P["effective"])}.</p>' + body + "</article>")
build("/privacy", "Privacy Policy | Douglas Mangeris for Congress, CO-4",
      "What this campaign website collects through the Join and Volunteer forms and analytics, how donations through PayPal work, and how to ask for your data to be deleted.",
      "Privacy policy", main, "WebPage")

# llms.txt from every page's own title and description
def line(p):
    t, d, c = meta(open(p, encoding="utf-8").read())
    return f"- [{t.split(' | ')[0]}]({c or SITE + '/' + p[:-5]}): {d}"
issues = sorted(glob.glob("issues/*.html"))
txt = ["# Douglas (Doug) Mangeris for Congress, Colorado's 4th District", "",
       "> Official campaign website of Douglas (Doug) Mangeris, Libertarian candidate for U.S. House in Colorado's 4th Congressional District. He ran in 2026 and is running again in the November 7, 2028 general election. Paid for by Mangeris4ThePeople. X: @MericanDreamz.", "",
       "## Campaign", ""] + [line(p) for p in ["index.html", "about.html", "2028-election.html", "2026-results.html"]] + \
      ["", "## Issues", ""] + [line(p) for p in ["issues.html"] + issues] + \
      ["", "## Questions and policies", "", line("faq.html"), line("privacy.html"), ""]
open("llms.txt", "w", encoding="utf-8").write("\n".join(txt))
print(f"faq.html ({n} answers from {len(groups)} pages), privacy.html, llms.txt")
