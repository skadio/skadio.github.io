"""Generate GitHub Pages agent exports using Python 3.10+ (standard library)."""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
BASE = re.search(r"^url\s*:\s*(\S+)", (ROOT / "_config.yml").read_text("utf8"), re.M)[1]
DESCRIPTIONS = {
    "index": "Professional biography, industry leadership and research interests.",
    "publications": "Research papers, patents, theses, slides and supplementary material.",
    "talks": "Invited talks, tutorials, keynotes and recordings.",
    "teaching": "Courses, supervision, student research and teaching resources.",
    "service": "Conference organization, editorial roles and professional service.",
    "software": "Open-source AI, machine learning and optimization projects.",
    "resources": "Academic, technical and reference resources.",
    "terms": "Terms and privacy policy.",
    "sitemap": "Directory of public pages.",
}
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
SLIDES = {
    "S42373.pdf": "2022_NVIDIA_GTC_Kadioglu.pdf",
    "2025_AAAI_Text2Zinc.pdf": "2025_AAAI_Text2Zinc_Kadioglu.pdf",
    "Kadioglu_CPAIOR_2023.pdf": "2023_CPAIOR_Kadioglu.pdf",
    "2025_IAAI_BoolXAI.pdf": "2025_IAAI_BoolXAI_Kadioglu.pdf",
    "2025_IJCAI_Balans.pdf": "2025_IJCAI_Balans_Kadioglu.pdf",
}


def slide_url(match):
    name = SLIDES.get(match[1], match[1])
    if not (ROOT / "files" / name).is_file():
        raise ValueError(f"Missing slide deck: {name}")
    return f"{BASE}/files/{name}"


def clean(text):
    """Keep expandable sections and links, dropping presentation markup."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"(?m)^\[comment\]:.*$|^{% include (?:base_path|toc) %}$|^-{3,}\s*$", "", text)
    text = re.sub(r"<summary>(.*?)</summary>", r"## \1", text)
    text = re.sub(r"<br\s*/?>", " ", text)
    text = re.sub(r"</?(?:details|span|i)\b[^>]*>", "", text)
    text = re.sub(r'\[<a [^>]*>\s*(.*?)</a>\]\(([^)]+)\)', r'[\1](\2)', text)
    text = re.sub(r'<a href="([^"]+)"[^>]*>\s*(.*?)</a>', r'[\2](\1)', text)
    # Some links use an older URL as the label inside a second Markdown link.
    text = re.sub(r"\]\(\[https?://[^\]]+\]\((https?://[^)]+)\)\)", r"](\1)", text)
    text = re.sub(r"https://nbviewer\.org/github/skadio/skadio\.github\.io/blob/master/files/([^/)\s]+\.pdf)",
                  slide_url, text)
    # Keep the visible bracketed venue and resource labels without nested link text.
    text = re.sub(r"\[\[([^\]\n]+)\] +([^\]\n]+)\]\(", r"[\1] [\2](", text)
    text = re.sub(r"\[\[([^\]\n]+)\]\]\((https?://[^\s)]+)\)", r"[[\1](\2)]", text)
    text = re.sub(r"\]\((/[^)]+)\)", lambda m: "](" + urljoin(BASE, m[1]) + ")", text)
    text = re.sub(r"(?m)^ +## ", "## ", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    leftover = re.search(r"{[{%]|</?[a-zA-Z]+\b[^>]*>", text)
    if leftover:
        raise ValueError(f"Unconverted markup: {leftover[0]}")
    return text


def research(text):
    """Preserve source order and associate continuation lines with each bullet."""
    topic = None
    for part in re.split(r"(?m)(?=^## |^\* )", text):
        if part.startswith("## "):
            topic = part.splitlines()[0][3:].strip()
        elif part.startswith("* "):
            label = re.match(r"\*\s+`([^`]+)`", part)
            tag = label[1].strip() if label else ""
            part = re.sub(r"\[\[([^\]]+)\]\(([^)]+)\)\]", r"[\1](\2)", part)
            links = list(LINK.finditer(part))
            if not topic or not links:
                raise ValueError(f"Unrecognized publication: {part}")
            title, url = links[0].groups()
            kind = {"Patents": "patent", "Theses": "thesis"}.get(topic, "publication")
            item = dict(type=kind, topic=topic, title=html.unescape(title), url=url)
            if kind == "patent":
                item["identifier"] = tag
                item["year"] = int(tag.split("-")[0])
            elif tag:
                match = re.fullmatch(r"(.+?)(?:\s+(\d{4})|'(\d{2}))", tag)
                if not match:
                    raise ValueError(f"Check venue and year: {tag}")
                item["venue"] = match[1]
                item["year"] = int(match[2] or "20" + match[3])
            item["links"] = [dict(label=m[1], url=m[2]) for m in links[1:]]
            tail = part[links[0].end():]
            notes = LINK.sub("", tail).strip(" ,|\n")
            if notes:
                item["notes"] = " ".join(LINK.sub(r"\1", tail).split())
            yield item


def exports():
    pages = {}
    for source in sorted((ROOT / "_pages").glob("*.md")):
        _, meta, body = source.read_text("utf8").split("---", 2)
        if "sitemap: false" in meta:
            continue
        path = re.search(r"^permalink:\s*(\S+)", meta, re.M)[1]
        slug = path.strip("/") or "index"
        title = re.search(r'^title:\s*"([^"]+)"', meta, re.M)[1]
        pages[slug] = (path, title, body)
    if pages.keys() != DESCRIPTIONS.keys():
        raise ValueError("Update DESCRIPTIONS for changed pages")

    directory = ["# Serdar Kadıoğlu", "",
                 "> Academic and professional site covering applied AI, machine learning, "
                 "automated reasoning and optimization.", "", "## Pages", ""]
    listing = []
    for slug, desc in DESCRIPTIONS.items():
        path, title, _ = pages[slug]
        directory.append(f"- [{title}]({BASE}{path}index.md): {desc}")
        listing.append(f"- [{title}]({BASE}{path})")
    yield "llms.txt", "\n".join(directory)

    for slug, (path, title, body) in pages.items():
        text = "\n".join(listing) if slug == "sitemap" else clean(body)
        if slug == "publications":
            records = list(research(text))
            catalog = dict(source=BASE + path, person=BASE + "/#person", records=records)
            yield "data/publications.json", json.dumps(catalog, indent=2, ensure_ascii=False)
            text = f"[Research catalog (JSON)]({BASE}/data/publications.json)\n\n" + text
        # A .txt source prevents Jekyll from converting the response to HTML.
        header = f"---\nlayout: null\nsitemap: false\npermalink: /{slug}.md\n---\n"
        yield f"agent/{slug}.txt", (
            header + f"> Site index: [{BASE}/llms.txt]({BASE}/llms.txt)\n\n"
            f"# {title} — Serdar Kadıoğlu\n\n{DESCRIPTIONS[slug]}\n\n"
            f"[Original page]({BASE}{path})\n\n{text}"
        )
        if path != "/":
            # Reuse the plain text of the flat URL so the two exports cannot drift.
            yield f"agent/{slug}-index.txt", (
                header.replace(f"/{slug}.md", f"{path}index.md")
                + "{% assign original = site.pages | where: 'url', '/" + slug
                + ".md' | first %}{{ original.content | strip }}"
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = []
    for name, output in dict(exports()).items():
        file = ROOT / name
        output += "\n"
        if file.exists() and file.read_text("utf8") == output:
            continue
        if args.check:
            stale.append(name)
        else:
            file.parent.mkdir(exist_ok=True)
            file.write_text(output, encoding="utf8", newline="\n")
    if stale:
        raise SystemExit("Run python _scripts/export.py to refresh " + ", ".join(stale))

