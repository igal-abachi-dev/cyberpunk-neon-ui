#!/usr/bin/env python3
"""Flag likely UI issues before rendering. Findings need browser verification."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

SOURCES = {".html", ".htm", ".css", ".astro", ".vue", ".svelte", ".jsx", ".tsx"}
SKIP = {"node_modules", "vendor", "dist", "build", "coverage", "out", "target", "storybook-static"}
HEX = re.compile(r"#(?:[\da-f]{3}|[\da-f]{4}|[\da-f]{6}|[\da-f]{8})\b", re.I)
SOLID = re.compile(r"#(?:[a-f0-9]{3}|[a-f0-9]{6})$", re.I)
CONTROL = re.compile(r"^(?:button|input|select|textarea|summary|a)(?![\w-])|"
                     r"(?:[.#-])(?:btn|button|link)(?![\w-])|\[role=['\"]?(?:button|link)\b", re.I)
BLOCK = re.compile(r"(?<![^{};])([^{};]+)\{([^{}]*)\}")
COMMENTS = re.compile(r"\{/\*.*?\*/\}|/\*.*?\*/|<!--.*?-->", re.S)


def luminance(color):
    def linear(pair):
        c = int(pair, 16) / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    if len(color) == 4:
        color = "#" + "".join(c * 2 for c in color[1:])
    r, g, b = (linear(color[n:n + 2]) for n in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


REDUCED = re.compile(r"prefers-reduced-motion", re.I)
LENGTH = re.compile(r"-?(?:\d*\.)?\d+(?:px|rem|em)?")
BLACK = re.compile(r"\bblack\b|#000(?:000)?(?:[\da-f]{2})?\b|(?:rgba?|hsla?)\(\s*0[\s,]+0[\s,]+0\b", re.I)
FOCUS_STYLE = re.compile(r"^(?:[\w-]+:)*focus(?:-visible|-within)?:(?:[\w-]+:)*"
                         r"(?:ring|outline|border|shadow)(?!-(?:none|0)\b)(?:-|$)")
PLAIN_ELEMENT = re.compile(r"(?:main|section|article|header|footer|nav|aside|div|span|p|h[1-6]|ul|ol|li|dialog)(?=$|[:#])", re.I)
FIELD = re.compile(r"(?:input|textarea|select)(?![\w-])", re.I)
WRAPPER_FOCUS = re.compile(r":focus-within[^{}]*\{[^{}]*(?:outline\s*:\s*(?!none|0)|box-shadow\s*:\s*(?!none)|border(?:-color)?\s*:)", re.I)
SPINNER = re.compile(r"(?:[\w-]+:)*animate-(?:spin|ping|pulse|bounce)")
MOTION_NOTE = ("Infinite animation and no prefers-reduced-motion rule in the checked files. "
               "Stop or simplify it when motion is reduced.")


def split_top(value):
    """Split a comma list, ignoring commas inside parentheses."""
    parts, depth, current = [], 0, ""
    for char in value:
        depth += (char == "(") - (char == ")")
        if char == "," and depth == 0:
            parts.append(current)
            current = ""
        else:
            current += char
    return [p.strip() for p in parts + [current] if p.strip()]


def glow_blurs(layers):
    """Blur radii of colored shadow layers that have no offset, which read as glow."""
    blurs = []
    for layer in layers:
        text = layer.lower()
        if BLACK.search(text) or re.search(r"\binset\b", text):
            continue
        lengths = []
        for token in re.sub(r"[\w-]+\([^)]*\)", " ", text).split():
            if LENGTH.fullmatch(token):
                number = float(re.match(r"-?(?:\d*\.)?\d+", token)[0])
                lengths.append(number * 16 if token.endswith(("rem", "em")) else number)
        # A hard ring has no blur. Only a blurred, unoffset layer is a glow.
        if len(lengths) >= 3 and abs(lengths[0]) <= 2 and abs(lengths[1]) <= 2 and lengths[2] > 0:
            blurs.append(lengths[2])
    return blurs


def outline_removed(props):
    outline = props.get("outline", "").lower()
    return bool(re.match(r"(?:none|0(?:px)?)(?:\s|$)", outline)
                or props.get("outline-style", "").lower() == "none"
                or re.fullmatch(r"0(?:px)?", props.get("outline-width", "")))


def pixels(value):
    if re.fullmatch(r"(?:\d*\.)?\d+px|0", value):
        return float(value.removesuffix("px"))
    return None


def check_style(css, control, tokens, line, findings, selector="", wrapped=False):
    """Only compare explicit values in the same rule. No simulated cascade."""
    start_line = line
    props = {}
    for part in css.split(";"):
        key, _, value = part.partition(":")
        name = key.strip().lower()
        start = line + part.count("\n", 0, len(part) - len(part.lstrip()))
        line += part.count("\n")
        if not value or name.startswith("--"):
            continue
        if not props:
            start_line = start
        value = re.sub(r"\s*!important\s*$", "", value.strip(), flags=re.I)
        if not tokens:
            simple = re.sub(r"""url\([^)]*\)|"[^"]*"|'[^']*'""", "", value)
            for color in HEX.findall(simple):
                findings.append((start, "HEX", f"Check {color} against the project's color tokens."))
        if name == "background":
            props.pop("background-image", None)
            name = "background-color"
        props[name] = value

    fg, bg = props.get("color", ""), props.get("background-color", "")
    if SOLID.fullmatch(fg) and SOLID.fullmatch(bg) and props.get("background-image", "none") == "none":
        size = pixels(props.get("font-size", "")) or 0
        bold = props.get("font-weight") in {"bold", "700", "800", "900"}
        minimum = 3 if size >= 24 or (bold and size >= 56 / 3) else 4.5
        ratio = contrast(fg, bg)
        if ratio < minimum:
            findings.append((start_line, "CONTRAST",
                             f"{fg} on {bg} gives {ratio:.3f}:1. Check text against {minimum}:1 at rendered size."))
    if control:
        for dim in ("width", "height", "inline-size", "block-size"):
            size = pixels(props.get(dim, ""))
            lower = pixels(props.get("min-" + dim, "")) or 0
            if size is not None and max(size, lower) < 24:
                findings.append((start_line, "TARGET",
                                 f"{dim} {size:g}px. Verify the 24px hit area, spacing and exceptions."))
                break

    # Only judge removal where focus matters: focus selectors, controls, or a global reset.
    # Pseudo-elements, programmatic focus targets and :not(:focus-visible) are left alone.
    sel = selector.lower()
    skip = "::" in sel or re.search(r":not\(\s*:focus-visible\s*\)|tabindex=['\"]?-1", sel)
    focusy = ":focus" in sel or control or sel.strip() in {"*", "html", "body"}
    subjects = [re.split(r"[\s>+~]+", part.strip())[-1] for part in sel.split(",")]
    # A plain landmark, such as the skip-link target `main:focus`, is not a control.
    skip = skip or (bool(subjects) and all(PLAIN_ELEMENT.match(x) for x in subjects))
    # A field inside a wrapper that shows `:focus-within` lets the wrapper carry the indicator.
    skip = skip or (wrapped and bool(subjects) and all(FIELD.match(x) for x in subjects))
    if outline_removed(props) and focusy and not skip:
        visible = lambda key: props.get(key, "none").lower() not in {"none", "0", "0px", ""}
        replaced = ":focus" in sel and (visible("box-shadow") or any(
            visible(k) for k in ("border", "border-color", "background", "background-color", "text-decoration")))
        if not replaced:
            findings.append((start_line, "FOCUS",
                             "Outline removed with no replacement in this rule. "
                             "Confirm a visible :focus-visible style exists."))
    if re.search(r"\binfinite\b", props.get("animation", "") + " " + props.get("animation-iteration-count", ""), re.I):
        findings.append((start_line, "MOTION", MOTION_NOTE))
    for name in ("box-shadow", "text-shadow", "filter"):
        value = props.get(name, "")
        layers = (re.findall(r"drop-shadow\(((?:[^()]|\([^()]*\))*)\)", value)
                  if name == "filter" else split_top(value) if value.lower() != "none" else [])
        blurs = glow_blurs(layers)
        big = [b for b in blurs if b >= 32]
        if len(big) >= 2 or len(blurs) >= 4:
            findings.append((start_line, "GLOW",
                             f"{len(blurs)} glow layers in {name}, {len(big)} with a 32px or larger blur. "
                             "Check that it reads as a thin lit edge, not fog."))


def stylesheet(text, tokens, line, findings):
    wrapped = bool(WRAPPER_FOCUS.search(text))
    last = 0
    for match in BLOCK.finditer(text):
        line += text.count("\n", last, match.start(2))
        last = match.start(2)
        # A small icon inside a button is not itself the pointer target.
        selectors = (re.split(r"[\s>+~]+", s.strip())[-1] for s in match[1].split(","))
        control = any(CONTROL.search(s) and "::" not in s for s in selectors)
        check_style(match[2], control, tokens, line, findings, match[1], wrapped)


VOID = set("area base br col embed hr img input link meta param source track wbr".split())
FIELDS = {"select", "textarea", "input"}
UTILITY = re.compile(r"((?:[\w-]+:)*)(bg|text|size|w|h|border|ring|fill|stroke)-\[(#[\da-fA-F]+|[.\d]+px)\]")
PROPERTIES = {"bg": "background", "text": "color", "w": "width", "h": "height"}


class Markup(HTMLParser):
    """Track visible text, nested labels and explicit associations in static markup."""
    def __init__(self, tokens, findings):
        super().__init__()
        self.tokens, self.findings = tokens, findings
        self.stack, self.controls, self.labels = [], [], []

    def handle_starttag(self, tag, pairs):
        attrs = {k.lstrip(":"): (v or "").strip() for k, v in pairs}
        line = self.getpos()[0]
        hidden = "hidden" in attrs or attrs.get("aria-hidden") in ("true", "{true}")
        if self.stack and self.stack[-1]["hidden"]:
            hidden = True
        classes = attrs.get("class", attrs.get("classname", "")).split()
        node = dict(tag=tag, attrs=attrs, line=line, hidden=hidden,
                    text=bool(tag == "img" and attrs.get("alt")),
                    within=any(FOCUS_STYLE.match(w) and "focus-within:" in w for w in classes))
        if tag == "label" and not hidden:
            self.labels.append(node)
        field = tag in FIELDS
        action = (tag == "button" or (tag == "a" and "href" in attrs)
                  or attrs.get("role") in ("button", "link"))
        if (action or field) and not hidden:
            node["label"] = next((p for p in reversed(self.stack) if p["tag"] == "label"), None)
            self.controls.append(node)
        if not hidden:
            # Keep hover and theme variants separate from the default state.
            styles = {}
            for word in attrs.get("class", attrs.get("classname", "")).split():
                match = UTILITY.fullmatch(word)
                if match:
                    state, kind, value = match.groups()
                    prop = PROPERTIES.get(kind, kind)
                    if kind == "text" and value.endswith("px"):
                        prop = "font-size"
                    keys = ("width", "height") if kind == "size" else (prop,)
                    styles.setdefault(state, []).extend(f"{k}:{value}" for k in keys)
            words = attrs.get("class", attrs.get("classname", "")).split()
            for word in words:
                shadow = re.fullmatch(r"((?:[\w-]+:)*)(drop-)?shadow-\[(.+)\]", word)
                if shadow:
                    prop = "filter" if shadow[2] else "box-shadow"
                    value = shadow[3].replace("_", " ")
                    styles.setdefault(shadow[1], []).append(
                        f"{prop}:drop-shadow({value})" if shadow[2] else f"{prop}:{value}")
            if (action or field or "tabindex" in attrs) and any(
                    re.fullmatch(r"(?:[\w-]+:)*outline-none", w) for w in words) \
                    and not any(FOCUS_STYLE.match(w) for w in words) \
                    and not any(p["within"] for p in self.stack):
                self.findings.append((line, "FOCUS",
                                      "outline-none with no focus: ring, outline, border or shadow class. "
                                      "Confirm a visible :focus-visible style exists."))
            if not any(re.fullmatch(r"(?:[\w-]+:)*motion-reduce:(?:[\w-]+:)*animate-none", w) for w in words):
                if any(SPINNER.fullmatch(w) and "motion-safe:" not in w for w in words):
                    self.findings.append((line, "MOTION", MOTION_NOTE))
            if attrs.get("style"):
                styles.setdefault("", []).append(attrs["style"])
            for declarations in styles.values():
                check_style(";".join(declarations), action or field, self.tokens, line, self.findings)
        if tag not in VOID:
            self.stack.append(node)
        elif node["text"] and not hidden and self.stack:
            self.stack[-1]["text"] = True

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1]["tag"] != tag:
            return
        node = self.stack.pop()
        if self.stack and node["text"] and not node["hidden"] and tag not in FIELDS:
            self.stack[-1]["text"] = True

    def handle_data(self, data):
        if not self.stack:
            return
        tag = self.stack[-1]["tag"]
        if tag == "style":
            stylesheet(data, self.tokens, self.getpos()[0], self.findings)
        elif tag != "script" and data.strip().strip("{}").strip():
            self.stack[-1]["text"] = True

    def check_names(self):
        def target(label):
            return label["attrs"].get("for") or label["attrs"].get("htmlfor")

        ids = {target(label) for label in self.labels if label["text"] and target(label)}
        for node in self.controls:
            a, tag, parent = node["attrs"], node["tag"], node["label"]
            if a.get("aria-label") or a.get("aria-labelledby") or a.get("children"):
                continue
            if tag in FIELDS:
                kind = a.get("type", "").lower()
                if kind in {"hidden", "submit", "reset"} or (kind == "image" and a.get("alt")):
                    continue
                if kind == "button" and a.get("value"):
                    continue
                if a.get("id") in ids or (parent and parent["text"] and target(parent) in (None, a.get("id"))):
                    continue
            elif node["text"]:
                continue
            self.findings.append((node["line"], "NAME",
                                  f"Check <{tag}> for visible text, a label or an ARIA name."))


def jsx_style(match):
    """Convert simple literal style objects to declarations for HTMLParser."""
    declarations = []
    for key, string, number in re.findall(
            r"""(\w+)\s*:\s*(?:['"]([^'"]*)['"]|([\d.]+)(?![\w.]))""", match[1]):
        key = re.sub("[A-Z]", lambda m: "-" + m[0].lower(), key)
        if number and key != "font-weight":
            number += "px"
        declarations.append(f"{key}:{string or number}")
    return 'style="' + ";".join(declarations) + '"' + "\n" * match[0].count("\n")


def inspect(path, text, tokens=False, reduced=None):
    findings = []
    text = COMMENTS.sub(lambda m: "\n" * m[0].count("\n"), text)
    if path.suffix.lower() == ".css":
        stylesheet(text, tokens, 1, findings)
    else:
        if path.suffix.lower() in {".jsx", ".tsx", ".svelte", ".astro"}:
            text = re.sub(r"\bstyle\s*=\s*\{\{([^{}]*)\}\}", jsx_style, text)
            # Keep arrow functions in simple attributes from closing the tag early.
            text = re.sub(r"=\{(?:[^{}]|\{[^{}]*\})*\}",
                          lambda m: m[0].replace(">", "&gt;"), text)
        parser = Markup(tokens, findings)
        parser.feed(text)
        parser.close()
        parser.check_names()
    if reduced is None:
        reduced = bool(REDUCED.search(text))
    return sorted(f for f in findings if not (reduced and f[1] == "MOTION"))


def sources(path):
    if path.is_file():
        if path.suffix.lower() in SOURCES:
            yield path
    elif path.is_dir():
        for child in path.iterdir():
            if not child.is_symlink() and not child.name.startswith(".") and child.name not in SKIP:
                yield from sources(child)
    else:
        raise OSError(f"Missing path {path}")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("paths", nargs="+", type=Path, help="UI files or directories")
    cli.add_argument("--tokens", type=Path, action="append", default=[],
                     help="Allow literal colors in this file. Repeat for more files.")
    args = cli.parse_args()
    try:
        files = sorted({p for root in args.paths for p in sources(root)})
        if not files:
            cli.error("No supported UI files found.")
        allowed = {p.resolve() for p in args.tokens}
        texts = {path: path.read_text(encoding="utf-8-sig") for path in files}
        reduced = any(REDUCED.search(text) for text in texts.values())
        total = 0
        for path in files:
            tokens = path.name.lower() in {"theme.css", "tokens.css"} or path.resolve() in allowed
            for line, rule, note in inspect(path, texts[path], tokens, reduced):
                print(f"{path}:{line}: {rule} {note}")
                total += 1
        print(f"{len(files)} files checked, {total} findings for review")
        return int(bool(total))
    except (OSError, UnicodeError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
