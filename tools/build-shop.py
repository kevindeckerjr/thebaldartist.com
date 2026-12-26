#!/usr/bin/env python3
"""Builds shop/index.html from catalog.json.

One source of truth: edit catalog.json, run this, commit. The same catalog
file is what a Google Merchant / Meta product feed will be generated from.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cat = json.load(open(os.path.join(ROOT, "catalog.json"), encoding="utf-8"))
items = cat["items"]

MERCH = [i for i in items if i["type"] == "merch"]
DIGITAL = [i for i in items if i["type"] == "digital"]


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def money(v):
    return "${:,.2f}".format(v)


def card(item):
    title = esc(item["title"])
    price = money(item["price"])
    url = esc(item["buy_url"])
    img = item.get("image") or ""
    art = (
        f'<div class="art"><img src="/{esc(img)}" alt="{title}" loading="lazy" '
        f'width="600" height="600"></div>'
        if img and os.path.exists(os.path.join(ROOT, img))
        else f'<div class="art ph"><span>{title}</span></div>'
    )
    label = "Buy" if item["type"] == "merch" else "Download"
    return f"""      <a class="card" href="{url}">
        {art}
        <div class="meta">
          <h3>{title}</h3>
          <div class="row"><span class="price">{price}</span><span class="btn">{label}</span></div>
        </div>
      </a>"""


merch_html = "\n".join(card(i) for i in MERCH)
digital_html = "\n".join(card(i) for i in DIGITAL)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Shop &mdash; The Bald Artist</title>
<meta name="description" content="Cheeky merch and original art by The Bald Artist. Printed and shipped to your door, plus digital guides delivered by email.">
<link rel="canonical" href="https://thebaldartist.com/shop/">
<meta property="og:type" content="website">
<meta property="og:title" content="Shop &mdash; The Bald Artist">
<meta property="og:description" content="Cheeky merch and original art by The Bald Artist.">
<meta property="og:url" content="https://thebaldartist.com/shop/">
<meta name="twitter:card" content="summary_large_image">
<style>
  :root{{
    --bg:#000;
    --ink:#f5f5f7;
    --muted:rgba(245,245,247,.58);
    --faint:rgba(245,245,247,.14);
  }}
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{
    background:var(--bg);color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","Helvetica Neue",Helvetica,Arial,sans-serif;
    -webkit-font-smoothing:antialiased;
    min-height:100svh;padding:0 20px 80px;overflow-x:hidden;
  }}
  body::before{{
    content:"";position:fixed;inset:0;pointer-events:none;z-index:0;
    background:
      radial-gradient(90% 42% at 50% -6%, rgba(255,255,255,.075), transparent 70%),
      radial-gradient(64% 34% at 50% 58%, rgba(255,255,255,.05), transparent 72%);
  }}
  .wrap{{position:relative;z-index:1;max-width:1080px;margin:0 auto}}

  header{{padding:28px 0 0;display:flex;justify-content:center}}
  .brand{{font-size:13px;font-weight:600;letter-spacing:.42em;text-indent:.42em;
    color:var(--ink);text-decoration:none;white-space:nowrap}}

  .hero{{text-align:center;padding:56px 0 44px}}
  h1{{font-size:40px;font-weight:300;letter-spacing:-.01em}}
  .sub{{margin-top:14px;color:var(--muted);font-size:14px;line-height:1.6;max-width:52ch;margin-left:auto;margin-right:auto}}

  h2{{font-size:12px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;
    color:var(--muted);margin:0 0 18px}}

  .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px}}
  .grid + h2{{margin-top:56px}}

  .card{{
    display:flex;flex-direction:column;text-decoration:none;color:inherit;
    background:rgba(255,255,255,.042);
    border:1px solid rgba(255,255,255,.10);
    border-radius:20px;overflow:hidden;
    transition:background .25s ease,border-color .25s ease,transform .25s ease;
  }}
  .card:hover{{background:rgba(255,255,255,.075);border-color:rgba(255,255,255,.20);transform:translateY(-2px)}}
  .art{{position:relative;aspect-ratio:1/1;background:rgba(255,255,255,.04)}}
  .art img{{width:100%;height:100%;object-fit:cover;display:block}}
  .art.ph{{display:flex;align-items:center;justify-content:center;padding:24px;
    background:linear-gradient(160deg,rgba(255,255,255,.10),rgba(255,255,255,.02))}}
  .art.ph span{{font-size:12px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;
    text-align:center;line-height:1.7;color:rgba(245,245,247,.82)}}
  .meta{{padding:14px 14px 16px;display:flex;flex-direction:column;gap:12px;flex:1}}
  .meta h3{{font-size:13.5px;font-weight:500;line-height:1.45;color:var(--ink)}}
  .row{{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:10px}}
  .price{{font-size:14px;font-weight:600;letter-spacing:.01em}}
  .btn{{font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;
    padding:7px 13px;border-radius:999px;border:1px solid rgba(255,255,255,.22);
    color:var(--ink);background:rgba(255,255,255,.06);white-space:nowrap}}
  .card:hover .btn{{background:rgba(255,255,255,.16);border-color:rgba(255,255,255,.34)}}

  footer{{margin-top:64px;padding-top:26px;border-top:1px solid var(--faint);
    display:flex;flex-wrap:wrap;gap:18px;justify-content:center;font-size:12.5px}}
  footer a{{color:var(--muted);text-decoration:none}}
  footer a:hover{{color:var(--ink)}}

  @media (max-width:520px){{
    h1{{font-size:32px}}
    .grid{{grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}
    .meta{{padding:12px}}
    .meta h3{{font-size:12.5px}}
  }}
</style>
</head>
<body>
<div class="wrap">
  <header><a class="brand" href="/">THE BALD ARTIST</a></header>

  <div class="hero">
    <h1>Shop</h1>
    <p class="sub">Merch is printed and shipped to your door. Digital guides arrive by email.</p>
  </div>

  <h2>Merch</h2>
  <div class="grid">
{merch_html}
  </div>

  <h2>Digital guides</h2>
  <div class="grid">
{digital_html}
  </div>

  <footer>
    <a href="/">Home</a>
    <a href="/nocturne/">Nocturne</a>
    <a href="/return-policy.html">Returns</a>
  </footer>
</div>
</body>
</html>
"""

out = os.path.join(ROOT, "shop", "index.html")
open(out, "w", encoding="utf-8").write(html)
print("wrote", out, len(html), "bytes;", len(MERCH), "merch,", len(DIGITAL), "digital")
