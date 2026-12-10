#!/usr/bin/env python3
"""Fail if any CSS rule mixes :focus-visible and non-:focus-visible selectors in one top-level selector list.

Browsers without :focus-visible (Chromium < 86: older webOS / Tizen web views) drop the WHOLE rule when one selector
in its list is unknown, so Jellyfin's TV-mode `.show-focus:focus` selectors sharing that list are lost too.
A selector counts as :focus-visible when it contains it anywhere, including inside :has() / :not() arguments.

Usage: python3 tools/check_focus_visible.py [path]   (default: theme/denham.css)
Exit 0: no mixed rules. Exit 1: mixed rules listed. Exit 2: unreadable file or unbalanced braces. No dependencies."""
import os, re, sys

# At-rules whose block holds ordinary rules; every other block at-rule (@font-face, @keyframes, @page...) is skipped.
GROUPING = {"media", "supports", "layer", "container", "document", "scope", "starting-style"}
MARKER = re.compile(r"/\* ---- (\S+\.css) ---- \*/")


def strip_comments(css):
    """Blank out comments (newlines kept, so line numbers stay true). Comment markers inside strings are left alone."""
    out, i, n, quote = [], 0, len(css), None
    while i < n:
        c = css[i]
        if quote:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(css[i + 1]); i += 2; continue
            if c == quote:
                quote = None
            i += 1
        elif c in "\"'":
            quote = c; out.append(c); i += 1
        elif css.startswith("/*", i):
            end = css.find("*/", i + 2)
            end = n if end < 0 else end + 2
            out.append(re.sub(r"[^\n]", " ", css[i:end])); i = end
        else:
            out.append(c); i += 1
    return "".join(out)


def split_top_level(sel):
    """Split a selector list at commas that are not inside (), [] or a string."""
    parts, depth, quote, cur, i = [], 0, None, [], 0
    while i < len(sel):
        c = sel[i]
        if quote:
            if c == "\\" and i + 1 < len(sel):
                cur.append(sel[i:i + 2]); i += 2; continue
            if c == quote:
                quote = None
        elif c in "\"'":
            quote = c
        elif c in "([":
            depth += 1
        elif c in ")]":
            depth = max(0, depth - 1)
        elif c == "," and depth == 0:
            parts.append("".join(cur).strip()); cur = []; i += 1; continue
        cur.append(c); i += 1
    parts.append("".join(cur).strip())
    return [p for p in parts if p]


def walk(css, start, end, rules):
    """Collect (offset, selector) for every style rule in css[start:end]; recurse into grouping at-rules and nested rules."""
    i, prelude_start, depth, quote = start, start, 0, None
    while i < end:
        c = css[i]
        if quote:
            if c == "\\":
                i += 2; continue
            if c == quote:
                quote = None
        elif c in "\"'":
            quote = c
        elif c in "([":
            depth += 1
        elif c in ")]":
            depth = max(0, depth - 1)
        elif depth == 0 and c == ";":
            prelude_start = i + 1          # statement at-rule (@import ...;) or a declaration in a nested body
        elif depth == 0 and c == "{":
            close = matching_brace(css, i, end)
            prelude = css[prelude_start:i]
            text = prelude.strip()
            offset = prelude_start + (len(prelude) - len(prelude.lstrip()))
            if text.startswith("@"):
                name = re.match(r"@([-\w]+)", text)
                if name and name.group(1).lower() in GROUPING:
                    walk(css, i + 1, close, rules)
            elif text:
                rules.append((offset, text))
                walk(css, i + 1, close, rules)   # CSS nesting: rules inside a style rule body
            i = close + 1; prelude_start = i; continue
        elif depth == 0 and c == "}":
            raise ValueError(f"unbalanced '}}' at offset {i}")
        i += 1


def matching_brace(css, open_at, end):
    depth, quote, i = 0, None, open_at
    while i < end:
        c = css[i]
        if quote:
            if c == "\\":
                i += 2; continue
            if c == quote:
                quote = None
        elif c in "\"'":
            quote = c
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError(f"unclosed '{{' at offset {open_at}")


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, "theme", "denham.css")
    try:
        raw = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"check_focus_visible: {e}", file=sys.stderr); return 2
    # build.py writes "/* ---- NN-name.css ---- */" before each part, so a bundle line maps back to src/<name>:<line>
    markers = [(raw.count("\n", 0, m.start()) + 1, m.group(1)) for m in MARKER.finditer(raw)]
    css = strip_comments(raw)
    rules = []
    try:
        walk(css, 0, len(css), rules)
    except ValueError as e:
        print(f"check_focus_visible: {path}: {e}", file=sys.stderr); return 2
    bad = []
    for offset, sel in rules:
        parts = split_top_level(sel)
        fv = [p for p in parts if ":focus-visible" in p.lower()]
        if fv and len(fv) < len(parts):
            bad.append((css.count("\n", 0, offset) + 1, parts))
    for line, parts in bad:
        src = [f"src/{name}:{line - at}" for at, name in markers if at < line][-1:]
        where = f"{path}:{line}" + (f" ({src[0]})" if src else "")
        print(f"{where}: mixed :focus-visible selector list")
        for p in parts:
            print(f"    {'FV ' if ':focus-visible' in p.lower() else '   '}{' '.join(p.split())}")
    print(f"{len(bad)} mixed rule(s) in {len(rules)} rules checked: {path}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
