from __future__ import annotations
"""Construct knowledge graph"""

"""Canvas HTML -> readable markdown, stdlib only. Tables, lists and headings survive
(schedule tables are exactly the content the corpus historically lost)."""



import re
from html.parser import HTMLParser


class _Html2Md(HTMLParser):
    BLOCK = {"p", "div", "section", "article", "header", "footer"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip = 0  # inside <script>/<style>
        self.href: str | None = None
        self.list_stack: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"):
            self.skip += 1
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.out.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag in self.BLOCK:
            self.out.append("\n\n")
        elif tag == "br":
            self.out.append("\n")
        elif tag in ("ul", "ol"):
            self.list_stack.append(tag)
        elif tag == "li":
            self.out.append("\n" + "  " * (len(self.list_stack) - 1) + "- ")
        elif tag == "tr":
            self.out.append("\n| ")
        elif tag == "a":
            self.href = a.get("href")
        elif tag == "img" and a.get("alt"):
            self.out.append(f"[img: {a['alt']}]")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        elif tag in ("ul", "ol") and self.list_stack:
            self.list_stack.pop()
            self.out.append("\n")
        elif tag in ("td", "th"):
            self.out.append(" | ")
        elif tag == "a":
            if self.href and not self.href.startswith("#"):
                self.out.append(f" ({self.href})")
            self.href = None

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.out.append(re.sub(r"\s+", " ", data))

    def text(self) -> str:
        return re.sub(r"\n{3,}", "\n\n", "".join(self.out)).strip()


def html_to_md(html: str | None) -> str:
    if not html:
        return ""
    p = _Html2Md()
    try:
        p.feed(html)
    except Exception:
        return re.sub(r"<[^>]+>", " ", html)
    return p.text()

print(html_to_md("\u003Cp\u003E\u003Cspan\u003EIf you missed any \u003Cstrong\u003ESeminar\u003C/strong\u003E session and would like to attend the make-up session (\u003Cstrong\u003EDec 10, 12pm - 1pm\u003C/strong\u003E), please&nbsp;\u003C/span\u003E\u003Cspan\u003Eemail to \u003C/span\u003E\u003Ca href=\"mailto:scalab-computing@kth.se\" target=\"_blank\"\u003Escalab-computing@kth.se\u003C/a\u003E by \u003Cstrong\u003EDec 09\u003C/strong\u003E \u003Cspan\u003Eto book your session, with email subject \"ID1206, HT25, Seminar\u003Cstrong\u003E-X\u003C/strong\u003E make-up\", where Seminar-\u003Cstrong\u003EX\u003C/strong\u003E indicates either the 1st or 2nd seminar that you want to make up.&nbsp;\u003C/span\u003E\u003C/p\u003E"))