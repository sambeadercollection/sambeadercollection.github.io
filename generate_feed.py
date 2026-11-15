"""Reads index.html and rebuilds the product feeds + images.
Outputs: products.csv (Meta: Facebook/Instagram/WhatsApp), tiktok-products.csv (TikTok),
         feed.xml (RSS for Mailchimp "new item" emails), images/<id>.jpg, feed-state.json
Run:  python3 generate_feed.py        (needs Python 3 and Node.js)"""
import re, json, csv, base64, subprocess, os, sys, datetime, html as H
from email.utils import format_datetime

SITE_URL = "https://sambeadercollection.github.io"
BRAND = "Sam Beader Collection"
HERE = os.path.dirname(os.path.abspath(__file__))
p = lambda *a: os.path.join(HERE, *a)

src = open(p("index.html"), encoding="utf-8").read()
m = re.search(r"const P=(\[.*?\]);\nconst I=", src, re.S)
if not m: sys.exit("Could not find the product list (const P=...) in index.html")
P = json.loads(subprocess.check_output(["node", "-e", "console.log(JSON.stringify((" + m.group(1) + ")))"]))
I = json.loads(re.search(r"const I=(\{.*?\});\n", src, re.S).group(1))
num = lambda s: int(re.sub(r"\D", "", s))
slug = lambda s: "SB-" + re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

state = json.load(open(p("feed-state.json"))) if os.path.exists(p("feed-state.json")) else {}
now = datetime.datetime.now(datetime.timezone.utc)
os.makedirs(p("images"), exist_ok=True)
meta, items = [], []
for key, name, desc, price, *extra in P:
    pid = slug(name); img = pid + ".jpg"
    open(p("images", img), "wb").write(base64.b64decode(I[str(key)].split(",", 1)[1]))
    more = []
    for n2, xk in enumerate(extra[0] if extra else [], 2):
        fn = "%s-%d.jpg" % (pid, n2)
        open(p("images", fn), "wb").write(base64.b64decode(I[str(xk)].split(",", 1)[1]))
        more.append("%s/images/%s" % (SITE_URL, fn))
    if pid not in state: state[pid] = now.isoformat()
    opts = price if isinstance(price, list) else [[None, price]]
    for j, (label, pr) in enumerate(opts, 1):
        sku = pid if label is None else "%s-%d" % (pid, j)
        title = name if label is None else "%s (%s)" % (name, label)
        meta.append([sku, title, desc, "in stock", "new", "%d.00 KES" % num(pr),
                     SITE_URL + "/#shop", "%s/images/%s" % (SITE_URL, img), BRAND, pid, ",".join(more)])
    shown = " / ".join(("%s: %s" % (l, x)) if l else x for l, x in opts)
    items.append((pid, name, desc, shown, img))

def write(fn, head, rows):
    with open(p(fn), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(head); w.writerows(rows)
cols = ["title","description","availability","condition","price","link","image_link","brand","item_group_id","additional_image_link"]
write("products.csv", ["id"] + cols, meta)
write("tiktok-products.csv", ["sku_id"] + cols, meta)

rss = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0"><channel>',
       "<title>%s - New Items</title><link>%s/</link>" % (BRAND, SITE_URL),
       "<description>New handcrafted pieces from %s</description><language>en-ke</language>" % BRAND]
for pid, name, desc, shown, img in sorted(items, key=lambda x: state[x[0]], reverse=True):
    d = datetime.datetime.fromisoformat(state[pid])
    body = '<img src="%s/images/%s" width="400"><p>%s</p><p><b>Price: %s</b></p><p>Order on WhatsApp: 0723557195</p>' % (SITE_URL, img, H.escape(desc), H.escape(shown))
    rss.append("<item><title>%s</title><link>%s/#shop</link><guid isPermaLink=\"false\">%s</guid><pubDate>%s</pubDate><description><![CDATA[%s]]></description></item>"
               % (H.escape(name), SITE_URL, pid, format_datetime(d), body))
rss.append("</channel></rss>")
open(p("feed.xml"), "w", encoding="utf-8").write("\n".join(rss))
json.dump(state, open(p("feed-state.json"), "w"), indent=1)
print("Done:", len(P), "products,", len(meta), "feed rows")
