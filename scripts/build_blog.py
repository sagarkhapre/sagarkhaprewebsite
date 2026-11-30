"""Generate the blog home page, the category pages and the sitemap from blog/posts.js.

Run from the repository root:  python3 scripts/build_blog.py
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://sagarkhaprepodcast.in"

def load_js_array(text, name):
    m = re.search(r"window\." + name + r"\s*=\s*(\[.*?\n\]);", text, re.S)
    return json.loads(m.group(1))

DEFAULT_LEAD = "Latest stories, debates and myths, with my honest opinion. Cricket, health, Nagpur, business and everything in between."

# Google title (under 60 characters) and description for each category page.
# The description is also shown under the category heading.
CATEGORY_SEO = {
    "cricket-sports": ("Cricket & Sports blog: Vidarbha, IPL | Sagar Khapre",
        "Vidarbha cricket, IPL, young talent and the stories behind the scores, with takes from my conversations with players like Faiz Fazal and Akshay Wakhare."),
    "health-myths": ("Health myths blog: facts vs fiction | Sagar Khapre",
        "Viral health claims, food labels and everyday myths, checked against what doctors and experts on my podcast actually say. Not medical advice."),
    "ayurveda-spirituality": ("Ayurveda & Spirituality blog | Sagar Khapre",
        "Ayurveda, traditional healing and spirituality, tested first-hand. I visit, try and ask the hard questions, like when I tried Agnikarma myself."),
    "astrology-numerology": ("Astrology & Numerology blog | Sagar Khapre",
        "Kundali, numerology and astrology, explored with experts from my podcast. What people believe, what the experts say, and my honest take."),
    "nagpur-vidarbha": ("Nagpur & Vidarbha blog: city, people, issues | Sagar Khapre",
        "What is happening in Nagpur and Vidarbha: civic issues, local heroes, decisions that affect our region, and the stories that matter here."),
    "business-startups": ("Business & Startups blog: Nagpur founders | Sagar Khapre",
        "Founders, small businesses and money lessons from Nagpur and beyond, with takes from the entrepreneurs I meet on the podcast."),
    "tech-ai": ("Tech & AI blog: jobs, tools, future | Sagar Khapre",
        "AI, jobs and technology explained simply, from someone with 15 years in IT. What is hype, what is real, and what it means for you."),
    "my-take": ("My Take: debates and opinions | Sagar Khapre",
        "Big debates, viral moments and the news everyone is talking about, with my honest opinion. No party lines, just straight talk."),
}

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sept", "Oct", "Nov", "Dec"]

def esc(s):
    return s.replace("&", "&amp;")

def fmt(d):
    y, m, dd = d.split("-")
    return "%d %s %s" % (int(dd), MONTHS[int(m) - 1], y)

def cat_of(cats, slug):
    for c in cats:
        if c["slug"] == slug:
            return c
    return {"slug": slug, "name": slug, "cl": "c1"}

# The same card markup that blog/blog.js draws, written into the page so that
# search engines and slow phones see the posts without running JavaScript.
def listing(cats, posts, cur):
    def cover(p, logo):
        c = cat_of(cats, p["cat"])
        return ('<div class="cover ' + c["cl"] + '"><div class="big">' + p["big"] + '</div><div class="small">' + p["small"] + '</div>'
                + ('<img class="lg" src="/img/logo.jpg" alt="">' if logo else '') + '</div>')
    def hi_link(p):
        return ('<span class="hi-link" data-href="' + p["hi"] + '">हिंदी में पढ़ें &rarr;</span>') if p.get("hi") else ''
    def card(p):
        c = cat_of(cats, p["cat"])
        return ('<a class="card" href="/blog/' + p["slug"] + '/">' + cover(p, False) + '<div class="body"><span class="cat">' + esc(c["name"])
                + '</span><h3>' + p["title"] + '</h3><p class="ex">' + p["excerpt"] + '</p><div class="by">' + fmt(p["date"]) + ' &middot; '
                + p.get("read", "") + '</div>' + hi_link(p) + '</div></a>')
    tabs = '<a class="tab' + (" on" if cur == "all" else "") + '" href="/blog/">All</a>' + "".join(
        '<a class="tab' + (" on" if cur == c["slug"] else "") + '" href="/blog/category/' + c["slug"] + '/">' + esc(c["name"]) + '</a>' for c in cats)
    lst = [p for p in posts if cur == "all" or p["cat"] == cur]
    if not lst:
        return tabs, "", "", ' style="display:block"'
    f = lst[0]
    fc = cat_of(cats, f["cat"])
    feat = ('<a class="feat" href="/blog/' + f["slug"] + '/">' + cover(f, True) + '<div class="body"><span class="cat">' + esc(fc["name"])
            + '</span> <span class="cat alt">Latest</span><h2>' + f["title"] + '</h2><p class="ex">' + f["excerpt"] + '</p><div class="by">'
            + fmt(f["date"]) + ' &middot; ' + f.get("read", "") + '</div><span class="read">Read the full post &rarr;</span> ' + hi_link(f) + '</div></a>')
    return tabs, feat, "".join(card(p) for p in lst[1:]), ""

# Homepage "Latest takes": the 3 newest posts, between the BSTRIP markers in index.html.
def build_home_strip(cats, posts):
    path = os.path.join(ROOT, "index.html")
    html = open(path, encoding="utf-8").read()
    cards = "".join('<a class="bcard" href="/blog/' + p["slug"] + '/"><div class="bcov b' + cat_of(cats, p["cat"])["cl"] + '"><div class="big">'
                    + p["big"] + '</div><div class="small">' + p["small"] + '</div></div><div class="bbody"><span class="bcat">'
                    + esc(cat_of(cats, p["cat"])["name"]) + '</span><h3>' + p["title"] + '</h3></div></a>' for p in posts[:3])
    new = re.sub(r'(<div class="bstrip" id="bstrip">).*?(</div><!--/bstrip-->)', lambda m: m.group(1) + cards + m.group(2), html, count=1, flags=re.S)
    if new != html:
        open(path, "w", encoding="utf-8").write(new)

def main():
    js = open(os.path.join(ROOT, "blog", "posts.js"), encoding="utf-8").read()
    cats = load_js_array(js, "BLOG_CATEGORIES")
    posts = load_js_array(js, "BLOG_POSTS")
    tpl = open(os.path.join(ROOT, "scripts", "blog_template.html"), encoding="utf-8").read()

    def render(path, title, desc, eyebrow, h1, cat, lead=DEFAULT_LEAD):
        tabs, feat, grid, empty = listing(cats, posts, cat)
        html = (tpl.replace("{{TITLE}}", title).replace("{{DESC}}", desc).replace("{{PATH}}", path)
                   .replace("{{EYEBROW}}", eyebrow).replace("{{H1}}", h1).replace("{{CAT}}", cat)
                   .replace("{{LEAD}}", lead).replace("{{TABS}}", tabs).replace("{{FEAT}}", feat)
                   .replace("{{GRID}}", grid).replace("{{EMPTY}}", empty))
        out = os.path.join(ROOT, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(html)

    render("/blog/", "Blog | My Take by Sagar Khapre | Are Baap Re Podcast",
           "Sagar Khapre's honest take on cricket, health myths, Ayurveda, astrology, Nagpur, business and tech.",
           "The Are Baapre blog", "My <span>take</span>", "all")
    for c in cats:
        name = c["name"]
        seo = CATEGORY_SEO.get(c["slug"])
        title = seo[0] if seo else "%s | Sagar Khapre Blog" % name
        lead = seo[1] if seo else "Sagar Khapre's take on %s." % name.replace("&", "and").lower()
        render("/blog/category/%s/" % c["slug"], esc(title), esc(lead),
               "Category", name.replace("&", "<span>&amp;</span>"), c["slug"], esc(lead))
    build_home_strip(cats, posts)

    urls = [("/", "daily", "1.0"), ("/blog/", "weekly", "0.9")]
    urls += [("/blog/%s/" % p["slug"], "monthly", "0.8") for p in posts]
    # Translated versions (e.g. blog/<slug>/hi/) are added when the folder exists.
    urls += [("/blog/%s/%s/" % (p["slug"], lang), "monthly", "0.7") for p in posts for lang in ("hi", "mr")
             if os.path.exists(os.path.join(ROOT, "blog", p["slug"], lang, "index.html"))]
    urls += [("/blog/category/%s/" % c["slug"], "weekly", "0.6") for c in cats]
    latest = max([p["date"] for p in posts] or ["2026-11-12"])
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, freq, pr in urls:
        lines.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority></url>" % (SITE, u, latest, freq, pr))
    lines.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("Built blog home, %d category pages, sitemap with %d URLs" % (len(cats), len(urls)))

if __name__ == "__main__":
    main()
