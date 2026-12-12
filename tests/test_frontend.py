"""Check the published skill with python -m unittest discover -s tests."""

import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "cyberpunk-neon-ui"
REFS = SKILL / "references"
sys.path.insert(0, str(SKILL / "scripts"))
import audit_ui
from audit_ui import contrast
sys.path.pop(0)
SURFACES = ("background", "card", "accent")
TEXT = ("foreground", "muted-foreground", "primary", "success", "warning", "destructive")
EDGES = ("ring", "input")
FILLS = ("primary", "primary-hover")
COLORS = set(SURFACES + TEXT + EDGES + FILLS + ("primary-foreground", "border"))
SIZING = {"font-body", "font-display", "body-size", "title-size", "radius",
          "gap", "panel-pad", "control-height"}


def read_presets():
    """Read the flat, semicolon-terminated CSS examples in presets.md."""
    doc = (REFS / "presets.md").read_text(encoding="utf-8")
    presets = {}
    for key, block in re.findall(r'\[data-preset="([\w-]+)"\]\s*\{([^{}]*)\}', doc):
        if key in presets:
            raise ValueError(f"Duplicate preset {key}")
        tokens = presets[key] = {}
        for declaration in block.split(";"):
            if not declaration.strip():
                continue
            name, value = map(str.strip, declaration.split(":", 1))
            if name != "color-scheme":
                if not name.startswith("--"):
                    raise ValueError(f"{key}: expected a custom property, got {name}")
                name = name[2:]
            if name in tokens or not value:
                raise ValueError(f"{key}: duplicate or empty {name}")
            tokens[name] = value
    return presets


class PaletteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.presets = read_presets()

    def test_preset_roles(self):
        expected = {"tokyo-after-rain", "industrial-operations", "institutional-retrofuture",
                    "daylight-field-station", "cinematic-editorial", "precision-neutral",
                    "enterprise-console", "tactile-instruments"}
        self.assertEqual(set(self.presets), expected)
        for key, tokens in self.presets.items():
            with self.subTest(preset=key):
                self.assertIn(tokens.get("color-scheme"), ("light", "dark"))
                missing = (COLORS | SIZING) - tokens.keys()
                self.assertFalse(missing, f"Missing roles: {sorted(missing)}")
                for name in COLORS:
                    self.assertRegex(tokens[name], r"^#[A-Fa-f0-9]{6}$", name)

    def test_contrast(self):
        # Dividers are decorative. The focus outline is offset onto a surface.
        pairs = [(fg, bg, 4.5) for bg in SURFACES for fg in TEXT]
        pairs += [(fg, bg, 3) for bg in SURFACES for fg in EDGES]
        pairs += [("primary-foreground", fill, 4.5) for fill in FILLS]
        for key, tokens in self.presets.items():
            for fg, bg, minimum in pairs:
                with self.subTest(preset=key, foreground=fg, background=bg):
                    ratio = contrast(tokens[fg], tokens[bg])
                    self.assertGreaterEqual(
                        ratio, minimum,
                        f"{tokens[fg]} on {tokens[bg]} gives {ratio:.4f}:1, need {minimum}:1")

    def test_starter_tables_match_presets(self):
        doc = (REFS / "implementation.md").read_text(encoding="utf-8")
        for key in ("tokyo-after-rain", "industrial-operations", "institutional-retrofuture",
                    "daylight-field-station"):
            with self.subTest(preset=key):
                rows = [line for line in doc.splitlines() if line.startswith("| ")
                        and line.split("|")[1].strip().lower().replace(" ", "-") == key]
                self.assertEqual(len(rows), 2)
                tokens = self.presets[key]
                names = ("background", "card", "foreground", "muted-foreground",
                         "primary", "primary-foreground", "ring")
                self.assertEqual(re.findall(r"#[A-F0-9]{6}", "".join(rows).upper()),
                                 [tokens[name].upper() for name in names])
                ratio = contrast(tokens["primary"], tokens["primary-foreground"])
                self.assertIn(f"{ratio:.2f}:1", rows[1])


class AuditTests(unittest.TestCase):
    def rules(self, text, ext="html", tokens=False):
        return [rule for _, rule, _ in audit_ui.inspect(Path("ui." + ext), text, tokens)]

    def test_literal_contrast(self):
        self.assertEqual(contrast("#fff", "#000000"), 21)
        self.assertAlmostEqual(contrast("#777", "#fff"), 4.478, places=3)
        rule = "p {color:#777; background:#fff; %s}"
        self.assertEqual(self.rules(rule % "", "css", True), ["CONTRAST"])
        for large in ("font-size:24px", "font-size:19px;font-weight:bold"):
            self.assertEqual(self.rules(rule % large, "css", True), [])
        self.assertEqual(self.rules("p {color:#777a;background:#fff}", "css"), ["HEX", "HEX"])

    def test_css_context(self):
        css = """/* button {color:#ddd} */ :root {--ink:#222}
            #abc {color:var(--ink); filter:url(#fff)}
            button svg {width:16px} .btn {height:18px;min-height:24px}
            @media (width < 500px) {.icon-button {height:20px; border:1px solid #fefefe}}"""
        found = audit_ui.inspect(Path("ui.css"), css)
        self.assertEqual([(line, rule) for line, rule, _ in found], [(4, "HEX"), (4, "TARGET")])

    def test_named_controls(self):
        text = """<input id="user" /><label htmlFor="user">User</label>
            <label>City<select><option>Paris</option></select></label>
            <button><span>Save</span></button><a href="#fff"><img alt="Shop" /></a>
            <button aria-label="Open" onClick={() => open()}><Icon /></button>
            <textarea aria-labelledby="details"></textarea><span id="details">Details</span>
            <input type="hidden" /><input type="submit" />"""
        self.assertEqual(self.rules(text, "tsx"), [])

    def test_unnamed_controls(self):
        text = """<button><span aria-hidden="true">X</span></button>
            <input placeholder="Name"><select><option>Paris</option></select>
            <a href="/"><img alt=""></a><div role="button" aria-label=" "></div>"""
        self.assertEqual(self.rules(text), ["NAME"] * 5)

    def test_components(self):
        text = """<button style={{backgroundColor: '#fff', color: '#ccc', width: 16}}
                  onClick={() => open()}><Icon /></button>"""
        self.assertCountEqual(self.rules(text, "tsx"), ["HEX", "HEX", "CONTRAST", "NAME", "TARGET"])
        text = '<button class="bg-[#fff] text-[#000] dark:bg-[#000] size-[20px]">Go</button>'
        self.assertCountEqual(self.rules(text, "vue"), ["HEX"] * 3 + ["TARGET"])
        for ext in ("astro", "svelte"):
            self.assertEqual(self.rules("<style>button {width:16px}</style>", ext), ["TARGET"])

    def test_removed_outline(self):
        flagged = ["button {outline:none}", "*:focus {outline:0}", "a {outline:none; text-decoration:underline}",
                   "input:focus-visible {outline-style:none}", "a:focus {outline:none; text-decoration:none}"]
        for css in flagged:
            with self.subTest(css=css):
                self.assertEqual(self.rules(css, "css", True), ["FOCUS"])
        fine = ["a:focus {outline:0; box-shadow:0 0 0 2px #fff}", "input:focus {outline:none; border-color:#0ff}",
                "a:focus {outline:none; text-decoration:underline}", "button:focus:not(:focus-visible) {outline:none}",
                "button {outline:2px solid transparent}", ".modal {outline:none}", "[tabindex='-1'] {outline:none}",
                "button::-moz-focus-inner {outline:0}", "button:focus {outline:none; box-shadow:none}"]
        for css in fine[:-1]:
            with self.subTest(css=css):
                self.assertEqual(self.rules(css, "css", True), [])
        self.assertEqual(self.rules(fine[-1], "css", True), ["FOCUS"])
        self.assertEqual(self.rules('<button style="outline:none;box-shadow:0 0 0 2px #fff">Go</button>', "html", True),
                         ["FOCUS"])

    def test_removed_outline_classes(self):
        for classes in ("outline-none", "focus:outline-none", "focus-visible:outline-none focus:ring-0"):
            with self.subTest(classes=classes):
                self.assertEqual(self.rules(f'<button className="{classes}">Go</button>', "tsx"), ["FOCUS"])
        for classes in ("focus:outline-none focus-visible:ring-2", "outline-none focus-visible:outline-2",
                        "outline-hidden", "focus:outline-none dark:focus-visible:border-2"):
            with self.subTest(classes=classes):
                self.assertEqual(self.rules(f'<button className="{classes}">Go</button>', "tsx"), [])
        self.assertEqual(self.rules('<div className="outline-none">x</div>', "tsx"), [])
        self.assertEqual(self.rules('<div tabindex="0" class="outline-none">x</div>'), ["FOCUS"])

    def test_real_world_patterns_are_not_flagged(self):
        # Patterns seen in finished sites that an earlier version of these rules got wrong.
        skip_target = ":focus-visible {outline:2px solid #0ff} main:focus {outline:none}"
        self.assertEqual(self.rules(skip_target, "css", True), [])
        self.assertEqual(self.rules("div:focus {outline:none} h1:focus {outline:0}", "css", True), [])
        self.assertEqual(self.rules("div[role=button]:focus {outline:none}", "css", True), ["FOCUS"])
        composite = """<style>
            .search:focus-within {outline:2px solid orange; outline-offset:2px}
            input {border:0; box-shadow:none; outline:0}
            input:focus-visible {outline:0}
            </style>"""
        self.assertEqual([r for r in self.rules(composite) if r == "FOCUS"], [])
        alone = "<style>input {outline:0} input:focus-visible {outline:0}</style>"
        self.assertEqual([r for r in self.rules(alone) if r == "FOCUS"], ["FOCUS", "FOCUS"])
        wrapped = '<label class="focus-within:ring-2"><input class="outline-none"></label>'
        self.assertEqual([r for r in self.rules(wrapped, "html") if r == "FOCUS"], [])
        led = """.play {box-shadow: inset 0 1px 0 rgb(255 255 255 / 0.28), 0 0 0 2px #0c0d10,
                 0 0 0 3px rgb(255 74 58 / 0.95), 0 0 14px rgb(255 74 58 / 0.55)}"""
        self.assertEqual(self.rules(led, "css", True), [])
        rings = ".a {box-shadow: 0 0 0 1px #0ff, 0 0 0 2px #f0f, 0 0 0 3px #ff0, 0 0 0 4px #0f0}"
        self.assertEqual(self.rules(rings, "css", True), [])
        self.assertEqual(self.rules(".a {box-shadow: inset 0 0 40px #0ff, inset 0 0 80px #f0f}", "css", True), [])

    def test_infinite_animation(self):
        spin = "@keyframes s {to {opacity:0}} .x {animation:s 1s linear infinite}"
        self.assertEqual(self.rules(spin, "css"), ["MOTION"])
        self.assertEqual(self.rules(".x {animation-iteration-count:infinite}", "css"), ["MOTION"])
        self.assertEqual(self.rules(".x {animation:s 1s 3}", "css"), [])
        self.assertEqual(self.rules(spin + " @media (prefers-reduced-motion: reduce) {.x {animation:none}}", "css"), [])
        self.assertEqual(audit_ui.inspect(Path("ui.css"), spin, reduced=True), [])
        self.assertEqual(self.rules("<style>%s</style>" % spin), ["MOTION"])
        for classes, expected in (("animate-spin", ["MOTION"]), ("motion-safe:animate-pulse", []),
                                  ("animate-bounce motion-reduce:animate-none", []),
                                  ("animate-ping motion-reduce:hover:animate-none", []), ("transition", [])):
            with self.subTest(classes=classes):
                self.assertEqual(self.rules(f'<span class="{classes}"></span>', "html"), expected)

    def test_scan_uses_project_wide_reduced_motion(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "tokens.css").write_text(".x {animation:s 1s infinite}")
            args = ["audit_ui.py", tmp]
            with patch.object(sys, "argv", args), redirect_stdout(StringIO()) as out:
                self.assertEqual(audit_ui.main(), 1)
                self.assertIn("tokens.css:1: MOTION", out.getvalue())
                (root / "base.css").write_text("@media (prefers-reduced-motion: reduce) {* {animation:none}}")
                self.assertEqual(audit_ui.main(), 0)

    def test_stacked_glow(self):
        flagged = ["box-shadow:0 0 60px #0ff, 0 0 90px #f0f", "text-shadow:0 0 4px #0ff,0 0 8px #0ff,0 0 12px #0ff,0 0 16px #0ff",
                   "filter:drop-shadow(0 0 40px cyan) drop-shadow(0 0 80px magenta)",
                   "box-shadow:0 0 2rem var(--x), 0 0 3rem rgb(255 0 255 / .5)"]
        for declaration in flagged:
            with self.subTest(declaration=declaration):
                self.assertEqual(self.rules(".a {%s}" % declaration, "css", True), ["GLOW"])
        fine = ["box-shadow:0 0 2px #0ff, 0 0 8px #0ff, 0 0 28px #0ff", "box-shadow:0 0 60px #0ff",
                "box-shadow:0 20px 60px rgba(0,0,0,.5), 0 8px 40px #000", "box-shadow:none",
                "box-shadow:0 0 40px #0ff, 0 12px 80px #f0f", "box-shadow:inset 0 0 0 1px #0ff",
                "filter:drop-shadow(0 0 40px cyan)"]
        for declaration in fine:
            with self.subTest(declaration=declaration):
                self.assertEqual(self.rules(".a {%s}" % declaration, "css", True), [])
        text = '<div class="shadow-[0_0_40px_#0ff,0_0_80px_#f0f]"></div>'
        self.assertEqual(self.rules(text, "html", True), ["GLOW"])
        self.assertEqual(self.rules('<div class="hover:drop-shadow-[0_0_40px_#0ff]"></div>', "html", True), [])

    def test_scan_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "node_modules").mkdir()
            (root / "node_modules/vendor.html").write_text("<button></button>")
            (root / "tokens.css").write_text("body {color:#000}")
            (root / "brand.css").write_text("body {color:#aaa}")
            args = ["audit_ui.py", tmp]
            with patch.object(sys, "argv", args), redirect_stdout(StringIO()) as out:
                self.assertEqual(audit_ui.main(), 1)
                self.assertIn("brand.css:1: HEX", out.getvalue())
                args.extend(["--tokens", str(root / "brand.css")])
                self.assertEqual(audit_ui.main(), 0)


class SkillTests(unittest.TestCase):
    def test_metadata(self):
        # Only the simple scalar format used by these two files is needed here.
        lines = (SKILL / "SKILL.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "---")
        fields = dict(line.split(": ", 1) for line in lines[1:lines.index("---", 1)] if line)
        self.assertEqual(fields["name"], SKILL.name)
        self.assertTrue(fields["description"].strip())
        lines = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "interface:")
        interface = {}
        for line in lines[1:]:
            if line.strip():
                key, value = line.split(": ", 1)
                self.assertRegex(key, r"^  \w+$")
                self.assertNotIn(key.strip(), interface)
                interface[key.strip()] = json.loads(value)
                self.assertIsInstance(interface[key.strip()], str)
        self.assertTrue(interface["display_name"].strip())
        self.assertIn(len(interface["short_description"]), range(25, 65))
        self.assertIn("$" + fields["name"], interface["default_prompt"].split())

    def test_local_links_and_gallery(self):
        referenced = set()
        for page in [ROOT / "README.md", *SKILL.rglob("*.md")]:
            content = page.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)]+)\)", content):
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                target = (page.parent / unquote(url.path)).resolve() if url.path else page
                with self.subTest(page=page.name, link=link):
                    self.assertTrue(target.exists(), f"Missing {target}")
                    if url.fragment and target.suffix == ".md":
                        headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                        ids = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                        self.assertIn(unquote(url.fragment), ids)
                    if page.name == "gallery.md" and target.parent == REFS / "examples":
                        self.assertGreater(target.stat().st_size, 0)
                        referenced.add(target)
        self.assertTrue(referenced)
        self.assertSetEqual(referenced, {f for f in (REFS / "examples").iterdir()
                                         if f.suffix.lower() in {".jpg", ".png", ".webp", ".jpeg"}})


if __name__ == "__main__":
    unittest.main()
