#!/usr/bin/env python3
"""Build gate-memo PDFs: one per memo, a combined file, and the blank template.

Every memo must fit one A4 page on its own; any overrun fails the build and
no combined output is written.
"""
import argparse
import base64
import html
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
FONTS = Path(__file__).resolve().parent / "fonts"
KIND_LABEL = {"feasibility": "Feasibility memo", "go-no-go": "Go/No-Go memo"}
KIND_ORDER = {"feasibility": 0, "go-no-go": 1}


def parse_yaml_block(text):
    """Flat `key: value` lines; only the first colon splits, so values keep colons."""
    data = {}
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key.strip()] = value
    return data


def parse_memo(text):
    """Return (frontmatter dict, body). Accepts `---` frontmatter or a leading fenced yaml block."""
    text = text.lstrip("\ufeff")
    m = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", text, re.S)
    if m:
        return parse_yaml_block(m.group(1)), text[m.end():].lstrip("\n")
    m = re.match(r"\A\s*```ya?ml[ \t]*\n(.*?)\n```[ \t]*(?:\n|\Z)", text, re.S)
    if m:
        return parse_yaml_block(m.group(1)), text[m.end():].lstrip("\n")
    return {}, text


def header_line(meta):
    kind = KIND_LABEL.get(meta.get("memo", ""), meta.get("memo", ""))
    date = meta.get("decided") or meta.get("filed") or ""
    date_label = ("decided " if meta.get("decided") else "filed " if meta.get("filed") else "") + date
    parts = [meta.get("project", ""), kind, meta.get("gate", ""), date_label.strip()]
    if meta.get("written"):
        parts.append(f"written {meta['written']}")
    return " \u00b7 ".join(p for p in parts if p)


_md = MarkdownIt("commonmark", {"html": False}).enable("table")


def render_memo(text):
    meta, body = parse_memo(text)
    body_html = _md.render(body)
    return (
        f'<section class="memo"><p class="meta">{html.escape(header_line(meta))}</p>'
        f"{body_html}</section>"
    )


def font_uri(name):
    data = (FONTS / name).read_bytes()
    return "data:font/woff2;base64," + base64.b64encode(data).decode()


def css():
    return """
@font-face{font-family:Geist;src:url(%s) format('woff2');font-weight:100 900}
@font-face{font-family:'Geist Mono';src:url(%s) format('woff2');font-weight:100 900}
@page{size:A4;margin:18mm 20mm}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:10.2pt/1.5 Geist,sans-serif;color:#000;background:#fff}
section.memo{break-inside:avoid}
section.memo+section.memo{break-before:page}
.meta{font:7.8pt/1.4 'Geist Mono',monospace;color:#6b5b3e;letter-spacing:.02em;margin:0 0 7mm;
  padding-bottom:2.5mm;border-bottom:.5pt solid #000}
h1{font-size:17pt;line-height:1.2;font-weight:600;margin:0 0 5mm;letter-spacing:-.01em}
p{margin:0 0 3mm}
ul{margin:0 0 3mm;padding-left:5mm}li{margin:0 0 1mm}
strong{font-weight:600}
table{width:100%%;border-collapse:collapse;margin:1mm 0 4mm;font-size:9.4pt;line-height:1.4}
th,td{text-align:left;vertical-align:top;padding:1.6mm 2.5mm 1.6mm 0;border-bottom:.4pt solid #999}
th{font-weight:600;border-bottom:.6pt solid #000}
code{font:8.8pt 'Geist Mono',monospace}
pre{font:8.6pt/1.45 'Geist Mono',monospace;margin:0 0 4mm;white-space:pre-wrap}
hr{border:0;border-top:.5pt solid #000;margin:4mm 0}
""" % (font_uri("geist-latin.woff2"), font_uri("geist-mono-latin.woff2"))


def wrap(sections_html):
    return (
        '<!doctype html><html lang="en-GB"><head><meta charset="utf-8">'
        f"<style>{css()}</style></head><body>{sections_html}</body></html>"
    )


def count_pages(pdf_bytes):
    return len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", pdf_bytes))


class Renderer:
    def __init__(self):
        from playwright.sync_api import sync_playwright

        self._pw = sync_playwright().start()
        self._browser = self._pw.chromium.launch()
        self._page = self._browser.new_page()

    def pdf(self, html_doc):
        self._page.set_content(html_doc, wait_until="load")
        self._page.evaluate("document.fonts.ready")
        return self._page.pdf(prefer_css_page_size=True, print_background=True)

    def close(self):
        self._browser.close()
        self._pw.stop()

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.close()


def check_memo_text(renderer, text):
    """Render one memo alone; return (pdf_bytes, pages)."""
    pdf = renderer.pdf(wrap(render_memo(text)))
    return pdf, count_pages(pdf)


def ordered_memos(memos_dir):
    files = {}
    for f in sorted(memos_dir.glob("*.md")):
        m = re.match(r"(.+)-(feasibility|go-no-go)\.md$", f.name)
        if m:
            files.setdefault(m.group(1), {})[m.group(2)] = f
    order_file = memos_dir / "ORDER"
    slugs = sorted(files)
    if order_file.exists():
        listed = [s.strip() for s in order_file.read_text().splitlines() if s.strip() and not s.startswith("#")]
        slugs = [s for s in listed if s in files] + [s for s in slugs if s not in listed]
    out = []
    for s in slugs:
        for kind in sorted(files[s], key=KIND_ORDER.get):
            out.append((s, kind, files[s][kind]))
    return out


def split_template(text):
    """Intro, feasibility block, go/no-go block: split on `---` rules outside code fences."""
    parts, cur, fenced = [], [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if line.strip() == "---" and not fenced:
            parts.append("\n".join(cur))
            cur = []
        else:
            cur.append(line)
    parts.append("\n".join(cur))
    return [p.strip("\n") for p in parts if p.strip()]


def render_intro(text):
    return f'<section class="memo">{_md.render(text)}</section>'


def build_template(renderer, template_md, out_pdf, log):
    parts = split_template(template_md.read_text())
    if len(parts) != 3:
        log(f"FAIL template: expected 3 parts, found {len(parts)}")
        return False
    htmls = [render_intro(parts[0]), render_memo(parts[1]), render_memo(parts[2])]
    ok = True
    for name, h in zip(("intro", "feasibility block", "go/no-go block"), htmls):
        n = count_pages(renderer.pdf(wrap(h)))
        log(f"template {name}: {n} page(s)")
        if n != 1:
            ok = False
    if not ok:
        return False
    pdf = renderer.pdf(wrap("".join(htmls)))
    n = count_pages(pdf)
    if n != 3:
        log(f"FAIL template combined: {n} pages, expected 3")
        return False
    out_pdf.write_bytes(pdf)
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--memos", type=Path, default=ROOT / "memos")
    ap.add_argument("--dist", type=Path, default=ROOT / "dist")
    ap.add_argument("--template", type=Path, default=ROOT / "template" / "gate-memo-template.md")
    ap.add_argument("--template-out", type=Path, default=None)
    args = ap.parse_args(argv)
    template_out = args.template_out or args.template.with_suffix(".pdf")

    args.dist.mkdir(parents=True, exist_ok=True)
    (args.dist / "memos").mkdir(exist_ok=True)
    lines = []

    def log(msg):
        lines.append(msg)

    summary, failed = [], []
    with Renderer() as r:
        if args.template.exists():
            ok = build_template(r, args.template, template_out, log)
            summary.append(f"{template_out.name}: 3 pages, {'OK' if ok else 'FAIL'}")
            if not ok:
                failed.append(args.template.name)
        built = []
        for slug, kind, path in ordered_memos(args.memos):
            text = path.read_text()
            pdf, n = check_memo_text(r, text)
            ok = n == 1
            summary.append(f"{path.name}: {n} page{'s' if n != 1 else ''}, {'OK' if ok else 'FAIL'}")
            log(f"{path.name}: {n} pages")
            if ok:
                built.append((path, pdf, text))
            else:
                failed.append(path.name)
        if not failed:
            for path, pdf, _ in built:
                (args.dist / "memos" / (path.stem + ".pdf")).write_bytes(pdf)
            if built:
                combined = r.pdf(wrap("".join(render_memo(t) for _, _, t in built)))
                (args.dist / "gate-memos.pdf").write_bytes(combined)
                summary.append(f"gate-memos.pdf: {count_pages(combined)} pages, OK")
        else:
            summary.append("no combined output written")

    print("\n".join(summary))
    (args.dist / "build.log").write_text("\n".join(lines + summary) + "\n")
    if failed:
        print("OVER ONE PAGE / FAILED: " + ", ".join(failed), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
