"""Pack the built Astro site (dist/) into one self-contained HTML file.

usage: python3 pack.py <repo>/dist <out.html>
"""
import base64, glob, json, mimetypes, os, re, sys

DIST, OUT = sys.argv[1], sys.argv[2]
BASE = "/helmholtz-ai-agentic-demonstrations"
CHROME_SCRIPTS = ("querySelector(`.wave`)", "ArrowLeft:`link[rel=prev]`")  # the wave, and keys + pause + privacy


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or ("font/otf" if path.endswith(".otf") else "application/octet-stream")
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


def local(url):
    """/helmholtz-ai-agentic-demonstrations/_astro/x.webp -> dist/_astro/x.webp"""
    return os.path.join(DIST, url[len(BASE):].lstrip("/"))


def route(href):
    """internal page link -> #/route"""
    return "#/" + href[len(BASE):].strip("/")


images = {}


def image_key(url):
    key = os.path.basename(url)
    images.setdefault(key, data_uri(local(url)))
    return key


def rewrite(html):
    # srcset (the logo's 1x/2x): keep the sharpest version as the only source
    def srcset(m):
        best = m.group(1).split(",")[-1].strip().split(" ")[0]
        return f'data-img="{image_key(best)}"'
    html = re.sub(r'src="[^"]*"\s+srcset="([^"]*)"', srcset, html)
    html = re.sub(rf'src="({BASE}/_astro/[^"]+)"', lambda m: f'data-img="{image_key(m.group(1))}"', html)
    html = re.sub(rf'href="({BASE}[^"#]*)"', lambda m: f'href="{route(m.group(1))}"', html)
    html = re.sub(r'<a ([^>]*)href="(https?://[^"]+)"', r'<a \1href="\2" target="_blank" rel="noopener"', html)
    return html


SCRIPT = re.compile(r"<script[^>]*>(.*?)</script>", re.S)
pages, css, chrome = {}, [], {}
for path in sorted(glob.glob(os.path.join(DIST, "**", "index.html"), recursive=True)):
    s = open(path, encoding="utf-8").read()
    key = "/" + os.path.relpath(os.path.dirname(path), DIST).replace(os.sep, "/").strip(".").strip("/")
    head = re.search(r"<head>(.*?)</head>", s, re.S).group(1)
    body = re.search(r"<body[^>]*>(.*)</body>", s, re.S).group(1)
    for style in re.findall(r"<style>(.*?)</style>", head, re.S):
        css.append(style)
    for href in re.findall(r'<link rel="stylesheet" href="([^"]+)"', head):
        css.append(open(local(href), encoding="utf-8").read())
    link = lambda rel: (re.search(rf'<link rel="{rel}" href="([^"]+)"', head) or [None, None])[1]
    # the page itself: everything between the logo and the footer
    content = re.search(r'<header class="brand".*?</header>(.*?)<footer class="band"', body, re.S).group(1)
    pages[key] = {
        "title": re.search(r"<title>(.*?)</title>", head, re.S).group(1),
        "prev": link("prev") and route(link("prev")),
        "next": link("next") and route(link("next")),
        "scripts": [code for code in SCRIPT.findall(content) if not any(c in code for c in CHROME_SCRIPTS)],
        "html": rewrite(SCRIPT.sub("", content)),
        "calm": '<canvas class="wave calm"' in body,  # a quieter wave behind long text
    }
    if key == "/":
        chrome = {
            "head": SCRIPT.search(head).group(0),  # pauses the motion before the first paint, if chosen earlier
            "wave": re.search(r'<canvas class="wave".*?</canvas>', body, re.S).group(0),
            "brand": rewrite(re.search(r'<header class="brand".*?</header>', body, re.S).group(0)),
            "band": rewrite(re.search(r'<footer class="band".*?</footer>', body, re.S).group(0)),
            "scripts": [code for code in SCRIPT.findall(body) if any(c in code for c in CHROME_SCRIPTS)],
        }

# fonts referenced from the CSS
styles = "\n".join(dict.fromkeys(css))
styles = re.sub(rf'url\(["\']?({BASE}/_astro/[^)"\']+)["\']?\)', lambda m: f'url("{data_uri(local(m.group(1)))}")', styles)

runtime = """
const pages = %s;
const images = %s;
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const brand = document.querySelector('.brand');
const band = document.querySelector('.band');
const listeners = [];

function attachImages(root) {
  for (const img of root.querySelectorAll('img[data-img]')) img.src = images[img.dataset.img];
}

function setLink(rel, href) {
  let link = document.head.querySelector(`link[rel=${rel}]`);
  if (!href) return link?.remove();
  if (!link) document.head.append(link = Object.assign(document.createElement('link'), { rel }));
  link.href = href;
}

// a page's scripts run each time it is shown; the window and document listeners they add go with the page
function runScripts(codes) {
  for (const [target, args] of listeners.splice(0)) target.removeEventListener(...args);
  const add = EventTarget.prototype.addEventListener;
  EventTarget.prototype.addEventListener = function (...args) {
    if (this === window || this === document) listeners.push([this, args]);
    return add.apply(this, args);
  };
  try {
    for (const code of codes) new Function(code)();
  } finally {
    EventTarget.prototype.addEventListener = add;
  }
}

function show() {
  const page = pages[decodeURIComponent(location.hash.slice(1)) || '/'] ?? pages['/'];
  while (brand.nextSibling !== band) brand.nextSibling.remove();
  const template = document.createElement('template');
  template.innerHTML = page.html;
  attachImages(template.content);
  band.before(template.content);
  document.title = page.title;
  document.querySelector('.wave').classList.toggle('calm', page.calm);
  setLink('prev', page.prev);
  setLink('next', page.next);
  document.documentElement.classList.remove('power-on');
  scrollTo(0, 0);
  runScripts(page.scripts);
}

attachImages(document.body);
show();
addEventListener('hashchange', () => {
  if (document.startViewTransition && !still) document.startViewTransition(show);
  else show();
});
""" % (json.dumps(pages, ensure_ascii=False), json.dumps(images))

favicon = data_uri(os.path.join(DIST, "favicon.png"))
html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>{pages['/']['title']}</title>
<link rel="icon" type="image/png" href="{favicon}">
{chrome['head']}
<style>{styles}</style>
</head>
<body>
{chrome['wave']}
{chrome['brand']}
{chrome['band']}
<script>{runtime}</script>
{''.join(f'<script type="module">{code}</script>' for code in chrome['scripts'])}
</body>
</html>
"""
open(OUT, "w", encoding="utf-8").write(html)
print(f"{len(pages)} pages, {len(images)} images, {len(html) / 1e6:.1f} MB -> {OUT}")
