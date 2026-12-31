"""Create a separate, non-indexable GitHub Pages preview of the finished Astro build."""
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import shutil
import sys
from urllib.parse import unquote, urlsplit

ORIGIN = "https://gis-lab.info"
SERVER = {"blog", "cgi-bin", "data", "docs", "forum", "other", "programs", "scripts", "share"}
EXTRA = {"images/logos/gis-lab_logos.7z", "images/qgis2google-09.swf"}
ROBOTS = '<meta name="robots" content="noindex,nofollow,noimageindex">'
REFERRER = '<meta name="referrer" content="no-referrer">'
NOTICE = '<p style="padding:12px 20px">Тестовая копия GIS-Lab. Платёжный виджет отключён.</p>'
WIDGET = re.compile(r'<iframe src="https://yoomoney\.ru/quickpay/shop-widget\?[^"]*"[^>]*></iframe>')
CSS_URL = re.compile(r"""(url\(\s*['"]?)(/(?!/)[^)'"\s]+)""", re.I)


class Demo:
    def __init__(self, base, files):
        self.base = base
        self.files = files

    def url(self, url):
        if not url.startswith("/") or url.startswith("//"):
            return url
        path = unquote(urlsplit(url).path[1:])
        if path in self.files or path + "index.html" in self.files:
            return self.base + url
        # Paths belonging to the live server must not point into another GitHub project.
        if (path.split("/", 1)[0] in SERVER or path in EXTRA
                or re.fullmatch(r"newsarchive\d*\.html", path)):
            return ORIGIN + url
        raise ValueError(f"Unknown local link: {url}")

    def html(self, source):
        source, widgets = WIDGET.subn(NOTICE, source)
        if widgets != 1 or "<iframe" in source:
            raise ValueError("Check the payment widget and embedded frames")
        page = Page(self, source).render()
        head, sep, _ = page.partition("</head>")
        if not sep or head.count(ROBOTS) != 1 or head.count('name="robots"') != 1:
            raise ValueError("Missing or conflicting robots tag")
        if "quickpay/shop-widget" in page or "sitemap-index.xml" in head:
            raise ValueError("Unexpected payment widget or sitemap")
        return page


class Page(HTMLParser):
    """Edit actual HTML tags by position, preserving whitespace, examples and entities."""
    def __init__(self, demo, source):
        super().__init__(convert_charrefs=False)
        self.demo = demo
        self.source = source
        self.lines = [0] + [m.end() for m in re.finditer("\n", source)]
        self.parts = []
        self.pos = 0

    def handle_starttag(self, tag, attrs):
        if tag not in ("a", "area", "img", "script", "link", "form", "meta", "head", "source", "pagefind-input"):
            return
        original = self.get_starttag_text()
        fields = dict(attrs)
        if tag == "head":
            replacement = original + ROBOTS + REFERRER
        elif tag == "meta" and fields.get("name") in ("robots", "referrer"):
            replacement = ""
        elif tag == "link" and fields.get("rel") == "sitemap":
            replacement = ""
        elif tag == "pagefind-input":
            # The module script cannot detect its own path via document.currentScript.
            base = self.demo.base
            replacement = (f'<pagefind-config bundle-path="{base}/pagefind/" '
                           f'base-url="{base}/"></pagefind-config>' + original)
        else:
            replacement = original
            for key, value in attrs:
                if key not in ("src", "href", "action") or not value:
                    continue
                new = self.demo.url(value)
                if new == value:
                    continue
                # Only prepend the host or base path. Keep the original escaped URL.
                match = re.search(rf"""\s{key}=\s*(['"])(.*?)\1""", original, re.I | re.S)
                if not match or unescape(match[2]) != value:
                    raise ValueError(f"Check attribute {key} in {original[:120]}")
                offset = match.start(2)
                replacement = original[:offset] + new[:-len(value)] + original[offset:]
        if original != replacement:
            line, col = self.getpos()
            start = self.lines[line - 1] + col
            self.parts.extend((self.source[self.pos:start], replacement))
            self.pos = start + len(original)

    def render(self):
        self.feed(self.source)
        self.close()
        self.parts.append(self.source[self.pos:])
        return "".join(self.parts)


def prepare(address, output):
    url = urlsplit(address)
    base = url.path.rstrip("/")
    if (url.scheme != "https" or not url.hostname or url.hostname.endswith("gis-lab.info")
            or url.query or url.fragment or not re.fullmatch(r"(?:/[\w.-]+)?", base)):
        raise ValueError(f"Check the Pages URL: {address}")
    dist = Path("dist").resolve()
    if output.resolve().is_relative_to(dist):
        raise ValueError("Pages output must be separate from dist")
    index = json.loads((dist / "pagefind/pagefind-entry.json").read_text("utf-8"))
    indexed = sum(lang["page_count"] for lang in index["languages"].values())
    files = {f.relative_to(dist).as_posix() for f in dist.rglob("*") if f.is_file()}
    files -= {"robots.txt", "CNAME"}
    files = {name for name in files if not re.fullmatch(r"sitemap[^/]*\.xml", name)}
    required = {"index.html", "404.html", "search/index.html", "qa/index.html", "pagefind/pagefind.js"}
    if not indexed or required - files:
        raise ValueError(f"Incomplete build: {required - files}")
    demo = Demo(base, files)
    output.mkdir(parents=True, exist_ok=False)
    pages = size = 0
    for name in sorted(files):
        src, dst = dist / name, output / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        if name.endswith(".html"):
            try:
                page = demo.html(src.read_text("utf-8"))
            except ValueError as err:
                raise ValueError(f"{name}: {err}") from err
            if name == "search/index.html" and f'bundle-path="{base}/pagefind/"' not in page:
                raise ValueError("Check the Pagefind UI configuration")
            dst.write_text(page, encoding="utf-8", newline="")
            pages += 1
        elif name.startswith("_astro/") and name.endswith(".css"):
            css = CSS_URL.sub(lambda m: m[1] + demo.url(m[2]), src.read_text("utf-8"))
            dst.write_text(css, encoding="utf-8", newline="")
        else:
            shutil.copyfile(src, dst)
        size += dst.stat().st_size
    if size > 1_000_000_000:
        raise ValueError("GitHub Pages size limit exceeded")
    print(f"{address}: {pages} HTML pages with noindex, {indexed} searchable, {size:,} bytes")


if __name__ == "__main__":
    prepare(sys.argv[1], Path(sys.argv[2]))
