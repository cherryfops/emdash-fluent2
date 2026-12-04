#!/usr/bin/env python3
"""Build seed/seed.json from the content modules in tools/content/.

EmDash seeds are JSON, but hand-maintaining several thousand lines of Portable
Text is hostile to editing. The content lives as a small Markdown subset in
Python modules; this script converts it and writes the seed.

    python3 tools/build-seed.py

Supported in the Markdown subset: `##`/`###` headings, paragraphs, bullet and
numbered lists, blockquotes, fenced code, and inline **bold**, *italic*,
`code` and [links](https://example.com).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from content_docs import DOCS
from content_posts import PAGES, POSTS

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "seed" / "seed.json"

INLINE = re.compile(
    r"(\*\*.+?\*\*|\*[^*\n]+?\*|`[^`\n]+`|\[[^\]]+\]\([^)]+\))"
)
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

_counter = {"block": 0, "span": 0}


def reset_keys() -> None:
    _counter["block"] = 0
    _counter["span"] = 0


def next_block_key() -> str:
    _counter["block"] += 1
    return f"b{_counter['block']}"


def span(text: str, marks: list[str] | None = None) -> dict:
    _counter["span"] += 1
    value = {"_type": "span", "text": text, "_key": f"s{_counter['span']}"}
    if marks:
        value["marks"] = marks
    return value


def inline(text: str) -> tuple[list[dict], list[dict]]:
    """Split a line into spans, collecting link mark definitions."""
    children: list[dict] = []
    mark_defs: list[dict] = []

    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            children.append(span(part[2:-2], ["strong"]))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            children.append(span(part[1:-1], ["em"]))
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            children.append(span(part[1:-1], ["code"]))
        elif part.startswith("[") and LINK.fullmatch(part):
            match = LINK.fullmatch(part)
            key = f"link{len(mark_defs) + 1}"
            mark_defs.append({"_type": "link", "_key": key, "href": match.group(2)})
            children.append(span(match.group(1), [key]))
        else:
            children.append(span(part))

    return children, mark_defs


def text_block(line: str, style: str = "normal", **extra) -> dict:
    children, mark_defs = inline(line)
    block = {
        "_type": "block",
        "_key": next_block_key(),
        "style": style,
        "children": children,
    }
    if mark_defs:
        block["markDefs"] = mark_defs
    block.update(extra)
    return block


def parse(markdown: str) -> list[dict]:
    reset_keys()
    lines = markdown.strip("\n").split("\n")
    blocks: list[dict] = []
    index = 0
    list_id = 0

    while index < len(lines):
        line = lines[index].rstrip()

        if not line.strip():
            index += 1
            continue

        if line.startswith("```"):
            language = line[3:].strip() or "text"
            index += 1
            code_lines: list[str] = []
            while index < len(lines) and not lines[index].startswith("```"):
                code_lines.append(lines[index])
                index += 1
            index += 1
            blocks.append(
                {
                    "_type": "code",
                    "_key": next_block_key(),
                    "code": "\n".join(code_lines),
                    "language": language,
                }
            )
            continue

        if line.startswith("### "):
            blocks.append(text_block(line[4:], "h3"))
            index += 1
            continue

        if line.startswith("## "):
            blocks.append(text_block(line[3:], "h2"))
            index += 1
            continue

        if line.startswith("> "):
            quote: list[str] = []
            while index < len(lines) and lines[index].startswith("> "):
                quote.append(lines[index][2:])
                index += 1
            blocks.append(text_block(" ".join(quote), "blockquote"))
            continue

        if re.match(r"^- ", line):
            list_id += 1
            while index < len(lines) and re.match(r"^- ", lines[index]):
                blocks.append(
                    text_block(
                        lines[index][2:],
                        listItem="bullet",
                        level=1,
                        listId=f"list{list_id}",
                    )
                )
                index += 1
            continue

        if re.match(r"^\d+\. ", line):
            list_id += 1
            start = int(re.match(r"^(\d+)\. ", line).group(1))
            while index < len(lines) and re.match(r"^\d+\. ", lines[index]):
                item = re.sub(r"^\d+\. ", "", lines[index])
                extra = {"listItem": "number", "level": 1, "listId": f"list{list_id}"}
                if not blocks or blocks[-1].get("listId") != f"list{list_id}":
                    extra["listStart"] = start
                blocks.append(text_block(item, **extra))
                index += 1
            continue

        paragraph: list[str] = [line]
        index += 1
        while (
            index < len(lines)
            and lines[index].strip()
            and not re.match(r"^(## |### |```|> |- |\d+\. )", lines[index])
        ):
            paragraph.append(lines[index].rstrip())
            index += 1
        blocks.append(text_block(" ".join(paragraph)))

    return blocks


def media(alt: str, filename: str) -> dict:
    # `file` is resolved against the seed's directory (seed/) and uploaded to
    # storage during setup. A bare `url` must be absolute, so a site-relative
    # /media path would fail production setup.
    return {"$media": {"file": f"media/{filename}", "alt": alt, "filename": filename}}


def doc_entry(item: dict) -> dict:
    return {
        "id": item["slug"],
        "slug": item["slug"],
        "status": "published",
        "data": {
            "title": item["title"],
            "excerpt": item["excerpt"],
            "section": item["section"],
            "order": item["order"],
            "content": parse(item["body"]),
        },
    }


def post_entry(item: dict) -> dict:
    return {
        "id": item["slug"],
        "slug": item["slug"],
        "status": "published",
        "data": {
            "title": item["title"],
            "excerpt": item["excerpt"],
            "featured_image": media(
                item["cover_alt"],
                f"{item['cover']}.png",
            ),
            "content": parse(item["body"]),
        },
        "bylines": [{"byline": item["byline"]}],
        "taxonomies": {
            "category": [item["category"]],
            "tag": item["tags"],
        },
    }


def page_entry(item: dict) -> dict:
    return {
        "id": item["slug"],
        "slug": item["slug"],
        "status": "published",
        "data": {
            "title": item["title"],
            "excerpt": item["excerpt"],
            "template": item.get("template", "default"),
            "content": parse(item["body"]),
        },
    }


SEED = {
    "$schema": "https://emdashcms.com/seed.schema.json",
    "version": "1",
    "meta": {
        "name": "Fluent — EmDash theme",
        "description": "A content theme built on Microsoft's Fluent 2 design language, with writing, documentation and a full token layer.",
        "author": "Cherry Fox",
    },
    "settings": {
        "title": "Fluent",
        "tagline": "A content theme for EmDash, built on Microsoft's Fluent 2 design language.",
        "postsPerPage": 12,
        "dateFormat": "MMMM d, yyyy",
        "timezone": "Europe/London",
    },
    "collections": [
        {
            "slug": "posts",
            "label": "Posts",
            "labelSingular": "Post",
            "description": "Essays, notes and release writing.",
            "icon": "article",
            "urlPattern": "/posts/{slug}",
            "supports": ["drafts", "revisions", "preview", "search", "seo"],
            "titleField": "title",
            "dateField": "publishedAt",
            "admin": {"listColumns": ["title", "excerpt"]},
            "fields": [
                {
                    "slug": "title",
                    "label": "Title",
                    "type": "string",
                    "required": True,
                    "searchable": True,
                },
                {"slug": "excerpt", "label": "Excerpt", "type": "text", "searchable": True},
                {"slug": "featured_image", "label": "Featured image", "type": "image"},
                {
                    "slug": "content",
                    "label": "Content",
                    "type": "portableText",
                    "searchable": True,
                },
            ],
        },
        {
            "slug": "docs",
            "label": "Documentation",
            "labelSingular": "Doc",
            "description": "Reference pages for the theme, grouped by section.",
            "icon": "book",
            "urlPattern": "/docs/{slug}",
            "supports": ["drafts", "revisions", "preview", "search", "seo"],
            "titleField": "title",
            "admin": {"listColumns": ["title", "section", "order"]},
            "fields": [
                {
                    "slug": "title",
                    "label": "Title",
                    "type": "string",
                    "required": True,
                    "searchable": True,
                },
                {"slug": "excerpt", "label": "Summary", "type": "text", "searchable": True},
                {
                    "slug": "section",
                    "label": "Section",
                    "type": "select",
                    "required": True,
                    "validation": {
                        "options": ["Foundations", "Components", "Guides"]
                    },
                },
                {
                    "slug": "order",
                    "label": "Order",
                    "type": "integer",
                    "required": True,
                    "indexed": True,
                    "defaultValue": 99,
                },
                {
                    "slug": "content",
                    "label": "Content",
                    "type": "portableText",
                    "searchable": True,
                },
            ],
        },
        {
            "slug": "pages",
            "label": "Pages",
            "labelSingular": "Page",
            "description": "Standalone pages outside the blog and docs.",
            "icon": "page",
            "urlPattern": "/pages/{slug}",
            "supports": ["drafts", "revisions", "preview", "search", "seo"],
            "titleField": "title",
            "fields": [
                {
                    "slug": "title",
                    "label": "Title",
                    "type": "string",
                    "required": True,
                    "searchable": True,
                },
                {"slug": "excerpt", "label": "Summary", "type": "text", "searchable": True},
                {
                    "slug": "content",
                    "label": "Content",
                    "type": "portableText",
                    "searchable": True,
                },
                {
                    "slug": "template",
                    "label": "Template",
                    "type": "select",
                    "defaultValue": "default",
                    "validation": {"options": ["default", "wide", "landing"]},
                },
            ],
        },
    ],
    "taxonomies": [
        {
            "name": "category",
            "label": "Categories",
            "labelSingular": "Category",
            "hierarchical": False,
            "collections": ["posts"],
            "terms": [
                {"slug": "design", "label": "Design"},
                {"slug": "engineering", "label": "Engineering"},
                {"slug": "product", "label": "Product"},
            ],
        },
        {
            "name": "tag",
            "label": "Tags",
            "labelSingular": "Tag",
            "hierarchical": False,
            "collections": ["posts"],
            "terms": [
                {"slug": "fluent", "label": "Fluent"},
                {"slug": "tokens", "label": "Tokens"},
                {"slug": "accessibility", "label": "Accessibility"},
                {"slug": "typography", "label": "Typography"},
                {"slug": "astro", "label": "Astro"},
                {"slug": "emdash", "label": "EmDash"},
                {"slug": "performance", "label": "Performance"},
                {"slug": "motion", "label": "Motion"},
                {"slug": "colour", "label": "Colour"},
                {"slug": "content-modelling", "label": "Content modelling"},
            ],
        },
    ],
    "bylines": [
        {
            "id": "byline-maya",
            "slug": "maya-chen",
            "displayName": "Maya Chen",
            "bio": "Design systems lead. Writes about tokens, type and the unglamorous parts of consistency.",
        },
        {
            "id": "byline-jonas",
            "slug": "jonas-weber",
            "displayName": "Jonas Weber",
            "bio": "Staff engineer. Builds content platforms and cares about what ships to the browser.",
        },
        {
            "id": "byline-priya",
            "slug": "priya-raman",
            "displayName": "Priya Raman",
            "bio": "Content strategist. Turns complex systems into pages people can actually read.",
        },
    ],
    "menus": [
        {
            "name": "primary",
            "label": "Primary navigation",
            "items": [
                {"type": "custom", "label": "Home", "url": "/"},
                {"type": "custom", "label": "Documentation", "url": "/docs"},
                {"type": "custom", "label": "Writing", "url": "/posts"},
                {"type": "page", "label": "About", "ref": "about"},
            ],
        }
    ],
    "widgetAreas": [
        {
            "name": "sidebar",
            "label": "Article sidebar",
            "description": "Shown beside article bodies on wide screens.",
            "widgets": [
                {"type": "component", "componentId": "core:search", "title": "Search"},
                {"type": "component", "componentId": "core:categories", "title": "Categories"},
                {
                    "type": "component",
                    "componentId": "core:recent-posts",
                    "title": "Recent writing",
                    "props": {"count": 4, "showDate": True},
                },
            ],
        },
        {
            "name": "footer",
            "label": "Footer",
            "description": "Shown in the footer's last column.",
            "widgets": [
                {
                    "type": "content",
                    "title": "About the theme",
                    "content": [
                        text_block(
                            "Fluent is an EmDash theme built on Microsoft's Fluent 2 design language. It is content-first, token-driven and designed to be forked."
                        )
                    ],
                }
            ],
        },
    ],
    "content": {
        "posts": [post_entry(item) for item in POSTS],
        "docs": [doc_entry(item) for item in DOCS],
        "pages": [page_entry(item) for item in PAGES],
    },
}


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(SEED, indent="\t", ensure_ascii=False) + "\n")
    print(
        f"wrote {OUT} ({OUT.stat().st_size:,} bytes): "
        f"{len(POSTS)} posts, {len(DOCS)} docs, {len(PAGES)} pages"
    )


if __name__ == "__main__":
    main()
