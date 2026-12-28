#!/usr/bin/env python3
"""Copies the marked part of README.md to index.html, index.md and llms.txt. Edit it only in README.md."""

import html
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
MARKED = re.compile(r"(<!-- list:start.*?-->\n)(.*?)(<!-- list:end -->)", re.S)
ENTRY = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\) - (.+)")


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\[([^\]]+)\]\(((?:https://|#)[^)\s]+)\)", r'<a href="\2">\1</a>', text)


def entry(item, cards):
    found = ENTRY.fullmatch(item)
    if not found:
        raise SystemExit(f"not '- [name](https://...) - What it does.': {item[:80]}")
    name, url, text = found.groups()
    link = f'<a href="{html.escape(url)}">{html.escape(name)}</a>'
    if cards:
        return f'<article class="card"><h3>{link}</h3><p>{inline(text)}</p></article>'
    return f"<li><strong>{link}</strong> - {inline(text)}</li>"


def to_html(markdown):
    out, cards = [], True
    for block in re.split(r"\n\s*\n", markdown.strip()):
        if heading := re.fullmatch(r"(##+) (.+)", block):
            depth = len(heading[1])
            cards = depth == 2  # projects under a ## heading are cards, under ### a list
            anchor = re.sub(r"[^a-z0-9]+", "-", heading[2].lower())
            out.append(f'<h{depth} id="{anchor}">{html.escape(heading[2])}</h{depth}>')
        elif block.startswith("- "):
            items = [" ".join(item.split()) for item in re.split(r"\n- ", block[2:])]
            if items[0].startswith("["):
                start, end = ('<div class="grid">', "</div>") if cards else ("<ul>", "</ul>")
                out.append("\n".join([start, *(entry(item, cards) for item in items), end]))
            else:
                out.append("<ul>\n" + "\n".join(f"<li>{inline(item)}</li>" for item in items) + "\n</ul>")
        elif block.startswith("**Status.**"):
            out.append(f'<div class="warn">{inline(" ".join(block.split()))}</div>')
        else:
            out.append(f"<p>{inline(' '.join(block.split()))}</p>")
    return "\n".join(out) + "\n"


def put(name, text):
    path = HERE / name
    page, found = MARKED.subn(lambda m: m[1] + text + m[3], path.read_text())
    if found != 1:
        raise SystemExit(f"{name}: needs one list:start and one list:end")
    path.write_text(page)


if __name__ == "__main__":
    source = MARKED.search((HERE / "README.md").read_text())
    if not source:
        raise SystemExit("README.md: needs one list:start and one list:end")
    put("index.md", source[2])
    put("llms.txt", source[2])
    put("index.html", to_html(source[2]))
