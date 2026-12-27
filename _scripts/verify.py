"""Validate source exports or a built site with python _scripts/verify.py _site."""
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

from export import BASE, DESCRIPTIONS, ROOT, exports


def verify(build=None):
    expected = dict(exports())
    for name, text in expected.items():
        assert (ROOT / name).read_text("utf8") == text + "\n", f"Stale export: {name}"
    assert {p.name for p in (ROOT / "agent").glob("*.txt")} == {
        Path(name).name for name in expected if name.startswith("agent/")
    }, "Remove obsolete agent exports"

    catalog = json.loads(expected["data/publications.json"])
    records = catalog["records"]
    source = (ROOT / "_pages/publications.md").read_text("utf8")
    source = re.sub(r"<!--.*?-->", "", source, flags=re.S)
    bullets = re.findall(r"^[-*+]\s+(.+)$", source, re.M)
    assert len(records) == len(bullets) > 0
    for entry, bullet in zip(records, bullets):
        assert entry["url"] in bullet and entry["title"], entry
        assert entry["type"] in {"publication", "thesis", "patent"}
        for link in [entry, *entry["links"]]:
            assert re.fullmatch(r"https?://[^\s]+", link["url"]), link
    print(f"Verified {len(records)} research entries against publications.md")
    if not build:
        return

    for name in ["llms.txt", "data/publications.json"]:
        assert (build / name).read_text("utf8").strip() == expected[name].strip()
    sitemap = ElementTree.parse(build / "sitemap.xml")
    urls = {el.text for el in sitemap.findall(".//{*}loc")}
    assert not any(url.lower().endswith(".pdf") for url in urls)
    for slug in DESCRIPTIONS:
        path = "" if slug == "index" else slug
        directory = build / path
        assert BASE + "/" + (path + "/" if path else "") in urls
        page = (directory / "index.html").read_text("utf8")
        md = (build / f"{slug}.md").read_text("utf8").strip()
        assert md == (directory / "index.md").read_text("utf8").strip(), slug
        assert md == expected[f"agent/{slug}.txt"].split("---\n", 2)[2].strip()
        assert f'{BASE}/{slug}.md' in page and "/llms.txt" in page
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
        nodes = [json.loads(block) for block in blocks]
        assert any(node.get("@id") == BASE + "/#person" for node in nodes)
        if slug == "publications":
            assert any(node.get("@type") == "Dataset" for node in nodes)
    print(f"Verified {len(DESCRIPTIONS)} pages, aliases, JSON-LD and sitemap")


if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
