# -*- coding: utf-8 -*-
"""Generate the project card SVGs and the two profile READMEs.

Each card is a standalone SVG: logo on the left, project name and a one-line
description on the right.  Cards are drawn on a canvas that is 16 px wider and
taller than the visible card, so that neighbouring cards keep a 16 px gutter
without any spacer element in the README.

Logos are read from the local clones of the sibling repositories
(``../<repo>/...``), so re-running this script picks up logo updates.  Raster
logos are embedded as data URIs; the fallback GitHub mark is the Iconify
``mdi/github`` path.

Usage (from the repository root):

    python scripts/gen_cards.py
"""

import base64
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "assets", "cards")

CARD_W, CARD_H = 260, 70
GAP = 10
CANVAS_W, CANVAS_H = CARD_W + GAP, CARD_H + GAP

PAD = 16
LOGO_BOX = 36
LOGO_INSET = 4
TEXT_X = PAD + LOGO_BOX + 10
LOGO_Y = 17
NAME_Y = 33
DESC_X = TEXT_X
DESC_Y = 53
NAME_SIZE = 13
DESC_SIZE = 11.5

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"

GITHUB_PATH = (
    "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 "
    "0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 "
    "17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 "
    "1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 "
    "1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 "
    "3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 "
    "3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 "
    "1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"
)

# name, english description, chinese description, logo source (relative to the
# sibling clone) or None for the GitHub fallback mark.
PROJECTS = [
    ("duckfn",
     "DuckDB extensions in plain Rust.",
     "用纯 Rust 写 DuckDB 扩展。",
     "../duckfn/docs/static/img/duckfn-logo.svg"),
    ("duckfn-kuva",
     "SVG charts from SQL.",
     "一条 SQL 出一张 SVG 图。",
     "../duckfn-kuva/docs/static/img/logo.svg"),
    ("duckfn-palette",
     "160 color functions for SQL.",
     "160 个颜色函数。",
     "../duckfn-palette/docs/static/img/logo.svg"),
    ("duckfn-statrs",
     "statrs statistics, in SQL.",
     "把 statrs 统计搬进 SQL。",
     "../duckfn-statrs/docs/static/img/logo.svg"),
    ("duckfn-quantstats",
     "Backtest metrics in SQL.",
     "SQL 里算回测指标。",
     "../duckfn-quantstats/docs/static/img/logo.svg"),
    ("duckfn-open",
     "Open paths and URLs from SQL.",
     "在 SQL 里打开路径和 URL。",
     "../duckfn-open/docs/static/img/logo.svg"),
    ("ktjs-vaadin",
     "Vaadin web components in Kotlin.",
     "Vaadin 组件的 Kotlin 封装。",
     "../ktjs-vaadin/docs/src/jsMain/resources/static/img/ktjs-vaadin-logo.svg"),
    ("ktjs-echarts",
     "echarts wrappers for Kotlin/JS.",
     "echarts 的 Kotlin 封装。",
     "../ktjs-echarts/docs/src/jsMain/resources/static/img/ktjs-echarts-logo.svg"),
    ("ktjs-iconify",
     "Iconify packages in Kotlin/JS.",
     "Iconify 的 Kotlin 封装。",
     "../ktjs-iconify/docs/src/jsMain/resources/static/img/ktjs-iconify-logo.svg"),
    ("siyuan-plugin-markmap-view",
     "Notes as a markmap mind map.",
     "笔记转成思维导图。",
     "../siyuan-plugin-markmap-view/icon.png"),
    ("siyuan-plugin-iconify-emoji",
     "Iconify in the emoji picker.",
     "emoji 面板里用 Iconify。",
     "../siyuan-plugin-iconify-emoji/icon.png"),
    ("maven-central-publishing",
     "One Maven Central bundle.",
     "合并成一次 Maven 发布。",
     None),
    ("dev-agent-skills",
     "Agent Skills, installed via npx.",
     "自用的 Agent Skills。",
     None),
    ("userscripts",
     "Tampermonkey scripts and styles.",
     "油猴脚本和 Stylus 样式。",
     None),
]

SECTIONS = [
    ("DuckDB extensions", "DuckDB 扩展", PROJECTS[0:6]),
    ("Kotlin/JS wrappers", "Kotlin/JS 包装", PROJECTS[6:9]),
    ("SiYuan plugins", "思源笔记插件", PROJECTS[9:11]),
    ("Tools I use myself", "自用工具", PROJECTS[11:14]),
]

THEMES = {
    "light": {
        "bg": "#f6f8fa",
        "stroke": "#d0d7de",
        "tile": "#ffffff",
        "name": "#1f2328",
        "desc": "#59636e",
        "mark": "#24292f",
    },
    "dark": {
        "bg": "#161b22",
        "stroke": "#30363d",
        "tile": "#eef2f6",
        "name": "#e6edf3",
        "desc": "#9198a1",
        "mark": "#24292f",
    },
}


def load_logo(path):
    """Return (viewBox, inner markup, xlink needed) for an SVG or raster logo."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".png":
        raw = base64.b64encode(open(path, "rb").read()).decode("ascii")
        return "0 0 512 512", (
            '<image x="0" y="0" width="512" height="512" '
            'href="data:image/png;base64,%s"/>' % raw
        ), False

    text = open(path, encoding="utf-8").read()
    open_tag = re.search(r"<svg\b[^>]*>", text, re.S).group(0)
    view_box = re.search(r'viewBox="([^"]+)"', open_tag)
    inner = text[text.index(open_tag) + len(open_tag):text.rindex("</svg>")]
    for tag in ("metadata", "title", "desc"):
        inner = re.sub(r"<%s\b[\s\S]*?</%s>" % (tag, tag), "", inner)
    # drop editor-only namespaces (Inkscape / Sodipodi) so the fragment is
    # namespace-clean once it is nested into the card
    inner = re.sub(r"<sodipodi:namedview\b[\s\S]*?(/>|</sodipodi:namedview>)", "", inner)
    inner = re.sub(r'\s+(?:sodipodi|inkscape):[\w.-]+="[^"]*"', "", inner)
    inner = re.sub(r"<\?xml[^>]*\?>", "", inner).strip()
    return (
        (view_box.group(1) if view_box else "0 0 512 512"),
        inner,
        "xlink:" in inner,
    )


def card_svg(name, desc, logo_path, theme):
    colors = THEMES[theme]
    if logo_path:
        view_box, inner, needs_xlink = load_logo(os.path.join(ROOT, logo_path))
    else:
        view_box = "0 0 24 24"
        inner = '<path fill="%s" d="%s"/>' % (colors["mark"], GITHUB_PATH)
        needs_xlink = False
    xlink = ' xmlns:xlink="http://www.w3.org/1999/xlink"' if needs_xlink else ""

    return """<svg xmlns="http://www.w3.org/2000/svg" width="{cw}" height="{ch}" viewBox="0 0 {cw} {ch}" role="img" aria-label="{name}">
  <rect x="0.5" y="0.5" width="{rw}" height="{rh}" rx="10" fill="{bg}" stroke="{stroke}"/>
  <rect x="{px}" y="{py}" width="{lb}" height="{lb}" rx="12" fill="{tile}"/>
  <svg{xlink} x="{lx}" y="{ly}" width="{li}" height="{li}" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">{inner}</svg>
  <text x="{tx}" y="{ny}" font-family="{font}" font-size="{name_size}" font-weight="600" fill="{name_color}">{name}</text>
  <text x="{dx}" y="{dy}" font-family="{font}" font-size="{desc_size}" fill="{desc_color}">{desc}</text>
</svg>
""".format(
        cw=CANVAS_W, ch=CANVAS_H,
        name=esc(name), desc=esc(desc), font=FONT,
        bg=colors["bg"], stroke=colors["stroke"], tile=colors["tile"],
        name_color=colors["name"], desc_color=colors["desc"],
        rw=CARD_W - 1, rh=CARD_H - 1,
        px=PAD, py=LOGO_Y, lb=LOGO_BOX,
        lx=PAD + LOGO_INSET, ly=LOGO_Y + LOGO_INSET,
        li=LOGO_BOX - 2 * LOGO_INSET,
        tx=TEXT_X, dx=DESC_X, ny=NAME_Y, dy=DESC_Y,
        name_size=NAME_SIZE, desc_size=DESC_SIZE,
        vb=view_box, inner=inner, xlink=xlink,
    )


def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def write_cards():
    for lang in ("en", "zh"):
        os.makedirs(os.path.join(CARDS, lang), exist_ok=True)
    for name, en, zh, logo in PROJECTS:
        for lang, desc in (("en", en), ("zh", zh)):
            for theme in ("light", "dark"):
                path = os.path.join(CARDS, lang, "%s-%s.svg" % (name, theme))
                with open(path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(card_svg(name, desc, logo, theme))
    print("wrote %d card files" % (len(PROJECTS) * 4))


def cards_html(projects, lang):
    cards = []
    for name, _, _, _ in projects:
        cards.append(
            '<a href="https://github.com/shijianjs/{0}"><picture>'
            '<source media="(prefers-color-scheme: dark)" srcset="assets/cards/{1}/{0}-dark.svg">'
            '<img src="assets/cards/{1}/{0}-light.svg" width="{2}" height="{3}" alt="{0}">'
            "</picture></a>".format(name, lang, CANVAS_W, CANVAS_H)
        )
    return " ".join(cards)


HEAD = """<div align="center">

# shijianjs

[English](https://github.com/shijianjs/shijianjs/blob/main/README.md) | [简体中文](https://github.com/shijianjs/shijianjs/blob/main/README.zh-CN.md)

{tagline}

[![Rust](https://img.shields.io/badge/Rust-000?logo=rust&logoColor=white)](https://github.com/shijianjs?tab=repositories&q=duckfn)
[![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?logo=kotlin&logoColor=white)](https://github.com/shijianjs?tab=repositories&q=ktjs)
[![DuckDB](https://img.shields.io/badge/DuckDB-FFF100?logo=duckdb&logoColor=black)](https://github.com/shijianjs?tab=repositories&q=duckfn)
[![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)](https://github.com/shijianjs?tab=repositories&q=siyuan)

<sub>{hint}</sub>

</div>
"""


def write_readme(path, tagline, hint, lang):
    parts = [HEAD.format(tagline=tagline, hint=hint)]
    for en_title, zh_title, projects in SECTIONS:
        title = en_title if lang == "en" else zh_title
        parts.append("## " + title + "\n\n" + cards_html(projects, lang) + "\n")
    text = "\n".join(parts)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", os.path.basename(path))


if __name__ == "__main__":
    write_cards()
    write_readme(os.path.join(ROOT, "README.md"),
                 "Rust extensions for DuckDB, Kotlin/JS wrappers for npm packages, a few SiYuan plugins.",
                 "Click a card to open its repository.",
                 "en")
    write_readme(os.path.join(ROOT, "README.zh-CN.md"),
                 "用 Rust 写 DuckDB 扩展，给 npm 包写 Kotlin/JS wrapper，顺手做了几个思源笔记插件。",
                 "点卡片进对应仓库。",
                 "zh")
