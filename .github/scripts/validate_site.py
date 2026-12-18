"""CI validation checks for Shubham Kumar Verma's pure HTML/CSS portfolio."""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

CANONICAL_ORIGIN = "https://shubham-kumar-verma.netlify.app/"

REQUIRED_FILES = [
    "index.html",
    "404.html",
    "CSS/Style.css",
    "robots.txt",
    "sitemap.xml",
    "manifest.webmanifest",
    "_headers",
    "netlify.toml",
    "googlec6f1e1e36cfe49f0.html",
    "Document/Shubham-Kumar-Verma-Resume.pdf",
    "Image/er-shubham-kumar-verma.jpeg",
]


def check_required_files() -> None:
    missing = [p for p in REQUIRED_FILES if not Path(p).is_file()]
    if missing:
        raise AssertionError(f"Missing required files: {missing}")
    print(f"OK: All {len(REQUIRED_FILES)} required files exist.")


def check_index_html() -> None:
    html = Path("index.html").read_text(encoding="utf-8")

    exec_scripts = re.findall(r'<script\b(?![^>]*application/ld\+json)', html, re.IGNORECASE)
    if exec_scripts:
        raise AssertionError(f"Executable <script> tags found in index.html: {len(exec_scripts)}")

    inline_handlers = re.findall(r'\son[a-z]+\s*=', html, re.IGNORECASE)
    if inline_handlers:
        raise AssertionError(f"Inline JS event handlers found in index.html: {inline_handlers}")

    canonical_match = re.search(r'<link\s+rel="canonical"\s+href="([^"]+)"', html, re.IGNORECASE)
    if not canonical_match or canonical_match.group(1) != CANONICAL_ORIGIN:
        raise AssertionError(f"Canonical URL mismatch: {canonical_match.group(1) if canonical_match else None}")

    json_ld_blocks = re.findall(
        r'<script\s+type="application/ld\+json">\s*([\s\S]*?)\s*</script>',
        html,
        re.IGNORECASE,
    )
    if len(json_ld_blocks) != 1:
        raise AssertionError(f"Expected exactly 1 JSON-LD block, found {len(json_ld_blocks)}")

    data = json.loads(json_ld_blocks[0])
    if "@graph" not in data or not data["@graph"]:
        raise AssertionError("JSON-LD @graph is missing or empty")

    refs = sorted(set(re.findall(r'(?:src|href)="((?:Image|Document|CSS)/[^"]+)"', html)))
    broken = [ref for ref in refs if not Path(ref).is_file()]
    if broken:
        raise AssertionError(f"Broken or case-mismatched local asset paths: {broken}")

    print(
        f"OK: index.html verified (0 executable scripts, 0 inline handlers, "
        f"valid JSON-LD @graph with {len(data['@graph'])} items, {len(refs)} local assets)."
    )


def check_seo_files() -> None:
    sitemap_text = Path("sitemap.xml").read_text(encoding="utf-8")
    root = ET.fromstring(sitemap_text)
    locs = [el.text for el in root.iter() if el.tag.endswith("loc") and el.text]
    if not locs or not all(loc.startswith(CANONICAL_ORIGIN) for loc in locs):
        raise AssertionError(f"Unexpected sitemap URLs: {locs}")

    robots_text = Path("robots.txt").read_text(encoding="utf-8")
    if f"Sitemap: {CANONICAL_ORIGIN}sitemap.xml" not in robots_text:
        raise AssertionError("robots.txt is missing canonical Sitemap directive")

    manifest = json.loads(Path("manifest.webmanifest").read_text(encoding="utf-8"))
    if not manifest.get("name"):
        raise AssertionError("manifest.webmanifest missing name")

    print(f"OK: sitemap.xml ({len(locs)} URLs), robots.txt, and manifest.webmanifest valid.")


def check_css() -> None:
    css = Path("CSS/Style.css").read_text(encoding="utf-8")
    opens = css.count("{")
    closes = css.count("}")
    if opens != closes:
        raise AssertionError(f"Unbalanced CSS braces in CSS/Style.css: {{ = {opens}, }} = {closes}")
    print(f"OK: CSS/Style.css syntax check passed ({opens} brace pairs).")


def main() -> int:
    os.chdir(Path(__file__).resolve().parents[2])
    check_required_files()
    check_index_html()
    check_seo_files()
    check_css()
    print("ALL CI CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
