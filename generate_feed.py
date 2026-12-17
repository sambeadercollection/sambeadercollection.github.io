"""Rebuilds the product feeds from products.json.
Outputs: products.csv (Meta: Facebook/Instagram/WhatsApp), tiktok-products.csv (TikTok),
         feed.xml (RSS for Mailchimp "new item" emails), feed-state.json
Run:  python3 generate_feed.py        (needs Python 3 only)"""
import re, json, csv, os, datetime, html as H
from email.utils import format_datetime

SITE_URL = "https://sambeadercollection.github.io"
BRAND = "Sam Beader Collection"
HERE = os.path.dirname(os.path.abspath(__file__))
p = lambda *a: os.path.join(HERE, *a)

products = json.load(open(p("products.json"), encoding="utf-8"))["products"]
num = lambda s: int(re.sub(r"\D", "", s))
slug = lambda s: "SB-" + re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
state = json.load(open(p("feed-state.json"))) if os.path.exists(p("feed-state.json")) else {}
now = datetime.datetime.now(datetime.timezone.utc)
meta, items = [], []
for d in products:
    pid = slug(d["name"]); name, desc, price = d["name"], d["desc"], d["price"]
    main = "%s/%s" % (SITE_URL, d["images"][0])
    more = ",".join("%s/%s" % (SITE_URL, x) for x in d["images"][1:])
    if pid not in state: state[pid] = now.isoformat()
    opts = price if isinstance(price, list) else [[None, price]]
    for j, (label, pr) in enumerate(opts, 1):
        sku = pid if label is None else "%s-%d" % (pid, j)
        title = name if label is None else "%s (%s)" % (name, label)
        meta.append([sku, title, desc, "in stock", "new", "%d.00 KES" % num(pr), SITE_URL + "/#shop", main, BRAND, pid, more])
    shown = " / ".join(("%s: %s" % (l, x)) if l else x for l, x in opts)
    items.append((pid, name, desc, shown, main))

def write(fn, head, rows):
    with open(p(fn), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(head); w.writerows(rows)
cols = ["title","description","availability","condition","price","link","image_link","brand","item_group_id","additional_image_link"]
write("products.csv", ["id"] + cols, meta)
write("tiktok-products.csv", ["sku_id"] + cols, meta)

rss = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0"><channel>',
       "<title>%s - New Items</title><link>%s/</link>" % (BRAND, SITE_URL),
       "<description>New handcrafted pieces from %s</description><language>en-ke</language>" % BRAND]
for pid, name, desc, shown, main in sorted(items, key=lambda x: state[x[0]], reverse=True):
    d = datetime.datetime.fromisoformat(state[pid])
    body = '<img src="%s" width="400"><p>%s</p><p><b>Price: %s</b></p><p>Order on WhatsApp: 0723557195</p>' % (main, H.escape(desc), H.escape(shown))
    rss.append("<item><title>%s</title><link>%s/#shop</link><guid isPermaLink=\"false\">%s</guid><pubDate>%s</pubDate><description><![CDATA[%s]]></description></item>"
               % (H.escape(name), SITE_URL, pid, format_datetime(d), body))
rss.append("</channel></rss>")
open(p("feed.xml"), "w", encoding="utf-8").write("\n".join(rss))
json.dump(state, open(p("feed-state.json"), "w"), indent=1)
print("Done:", len(products), "products,", len(meta), "feed rows")
