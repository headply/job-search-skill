#!/usr/bin/env python3
"""Makes a Word file from a CV or cover letter written in simple Markdown, and checks its claims.

  cvdoc.py build cv.md Name-CV.docx [--page a4|letter] [--font Calibri] [--size 10.5] [--lang en-GB] [--pdf]
  cvdoc.py check cv.md [--record record.md] [--posting posting.txt]

Python 3.9+, standard library only. Nothing is sent anywhere. --pdf uses LibreOffice when it is installed.
Exit codes: 0 fine, 1 `check` found something to look at, 2 the command could not be carried out.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
R = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006"
MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml"
HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
PAGES = {"a4": (11906, 16838), "letter": (12240, 15840)}  # in twentieths of a point
MARGIN = 1080  # 0.75 inch
INLINE = re.compile(r"\*\*(.+?)\*\*|\[([^\]]+)\]\(((?:https?://|mailto:)[^)\s]+)\)")
CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def parse(text):
    """[(kind, text)] with kind name, section, entry, bullet, contact or text."""
    blocks = []
    for raw in CONTROL.sub("", text.lstrip("\ufeff")).splitlines():
        line = raw.strip()
        if not line:
            continue
        for mark, kind in (("### ", "entry"), ("## ", "section"), ("# ", "name"), ("- ", "bullet"), ("* ", "bullet")):
            if line.startswith(mark):
                blocks.append((kind, line[len(mark):].strip()))
                break
        else:
            blocks.append(("contact" if blocks and blocks[-1][0] == "name" else "text", line))
    return blocks


def plain(text):
    """The text as a reader sees it, without Markdown marks."""
    return INLINE.sub(lambda m: m[1] or m[2], text)


def run(text, props=""):
    return f'<w:r>{f"<w:rPr>{props}</w:rPr>" if props else ""}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def runs(text, links):
    out, at = [], 0
    for m in INLINE.finditer(text):
        if m.start() > at:
            out.append(run(text[at:m.start()]))
        if m[1]:
            out.append(run(m[1], "<w:b/>"))
        else:
            links.append(m[3])
            out.append(f'<w:hyperlink r:id="link{len(links)}" w:history="1">{run(m[2], chr(60) + "w:rStyle w:val=" + chr(34) + "Hyperlink" + chr(34) + "/>")}</w:hyperlink>')
        at = m.end()
    if at < len(text):
        out.append(run(text[at:]))
    return "".join(out)


def document(blocks, page, links):
    width, height = PAGES[page]
    styles = {"name": "Title", "contact": "Contact", "section": "Heading1", "entry": "Heading2", "bullet": "ListBullet"}
    body = []
    for i, (kind, text) in enumerate(blocks):
        props = f'<w:pStyle w:val="{styles[kind]}"/>' if kind in styles else ""
        # The employer's line stays with its first bullet.
        if kind == "text" and i and blocks[i - 1][0] == "entry":
            props = '<w:pStyle w:val="Employer"/>'
        left, bar, right = text.rpartition(" | ") if kind == "entry" else (text, "", "")
        content = runs(left, links) + "<w:r><w:tab/></w:r>" + runs(right, links) if bar else runs(text, links)
        body.append(f"<w:p>{f'<w:pPr>{props}</w:pPr>' if props else ''}{content}</w:p>")
    return (f"{HEAD}<w:document {W} {R}><w:body>{''.join(body)}<w:sectPr><w:pgSz w:w=\"{width}\" w:h=\"{height}\"/>"
            f'<w:pgMar w:top="{MARGIN}" w:right="{MARGIN}" w:bottom="{MARGIN}" w:left="{MARGIN}" w:header="720" w:footer="720" w:gutter="0"/>'
            "</w:sectPr></w:body></w:document>")


def stylesheet(page, font, size, lang, letter):
    half, f = round(size * 2), quoteattr(font)
    right = PAGES[page][0] - 2 * MARGIN

    def style(ident, name, paragraph="", character="", based="Normal", following="Normal"):
        return (f'<w:style w:type="paragraph" w:styleId="{ident}"><w:name w:val="{name}"/><w:basedOn w:val="{based}"/>'
                f'<w:next w:val="{following}"/><w:qFormat/><w:pPr>{paragraph}</w:pPr><w:rPr>{character}</w:rPr></w:style>')

    return "".join([
        f"{HEAD}<w:styles {W}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii={f} w:hAnsi={f} w:eastAsia={f} w:cs={f}/>"
        f'<w:sz w:val="{half}"/><w:szCs w:val="{half}"/><w:lang w:val={quoteattr(lang)}/></w:rPr></w:rPrDefault><w:pPrDefault/></w:docDefaults>',
        f'<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/>'
        f'<w:pPr><w:spacing w:after="{160 if letter else 60}" w:line="259" w:lineRule="auto"/></w:pPr></w:style>',
        style("Title", "Title", '<w:spacing w:after="40" w:line="240" w:lineRule="auto"/>', '<w:b/><w:sz w:val="40"/><w:szCs w:val="40"/>', following="Contact"),
        style("Contact", "Contact", f'<w:spacing w:after="{320 if letter else 80}"/>'),
        style("Heading1", "heading 1", '<w:keepNext/><w:keepLines/><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="7F7F7F"/></w:pBdr>'
              '<w:spacing w:before="220" w:after="80"/><w:outlineLvl w:val="0"/>', f'<w:b/><w:sz w:val="{half + 4}"/><w:szCs w:val="{half + 4}"/>'),
        style("Heading2", "heading 2", f'<w:keepNext/><w:keepLines/><w:tabs><w:tab w:val="right" w:pos="{right}"/></w:tabs>'
              '<w:spacing w:before="120" w:after="0"/><w:outlineLvl w:val="1"/>', "<w:b/>", following="Employer"),
        style("Employer", "Employer", '<w:keepNext/><w:spacing w:after="40"/>', '<w:color w:val="404040"/>'),
        style("ListBullet", "List Bullet", '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr><w:spacing w:after="40"/>', following="ListBullet"),
        '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="1F4E9E"/><w:u w:val="single"/></w:rPr></w:style></w:styles>',
    ])


def build(source, target, page="a4", font="Calibri", size=10.5, lang="en-GB"):
    blocks = parse(source)
    if not blocks or blocks[0][0] != "name":
        raise ValueError("The first line must be the person's name: # Ada Obi")
    letter = not any(kind == "section" for kind, _ in blocks)
    links = []
    body = document(blocks, page, links)
    name = plain(blocks[0][1])
    title = f"{name} - {'Letter' if letter else 'CV'}"
    parts = {
        "[Content_Types].xml": f'{HEAD}<Types xmlns="{PKG}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            f'<Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="{MIME}.document.main+xml"/>'
            f'<Override PartName="/word/styles.xml" ContentType="{MIME}.styles+xml"/><Override PartName="/word/numbering.xml" ContentType="{MIME}.numbering+xml"/>'
            '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>',
        "_rels/.rels": f'{HEAD}<Relationships xmlns="{PKG}/relationships"><Relationship Id="rId1" Type="{REL}/officeDocument" Target="word/document.xml"/>'
            f'<Relationship Id="rId2" Type="{PKG}/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>',
        "docProps/core.xml": f'{HEAD}<cp:coreProperties xmlns:cp="{PKG}/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/">'
            f"<dc:title>{escape(title)}</dc:title><dc:creator>{escape(name)}</dc:creator><dc:language>{escape(lang)}</dc:language></cp:coreProperties>",
        "word/document.xml": body,
        "word/styles.xml": stylesheet(page, font, size, lang, letter),
        "word/numbering.xml": f'{HEAD}<w:numbering {W}><w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="singleLevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/>'
            '<w:numFmt w:val="bullet"/><w:lvlText w:val="&#8226;"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="284" w:hanging="227"/></w:pPr></w:lvl></w:abstractNum>'
            '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>',
        "word/_rels/document.xml.rels": f'{HEAD}<Relationships xmlns="{PKG}/relationships"><Relationship Id="rId1" Type="{REL}/styles" Target="styles.xml"/>'
            f'<Relationship Id="rId2" Type="{REL}/numbering" Target="numbering.xml"/>'
            + "".join(f'<Relationship Id="link{i}" Type="{REL}/hyperlink" Target={quoteattr(url)} TargetMode="External"/>' for i, url in enumerate(links, 1))
            + "</Relationships>",
    }
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as out:
        for path, content in parts.items():
            out.writestr(path, content)


def to_pdf(docx):
    office = shutil.which("soffice") or shutil.which("libreoffice")
    if not office:
        return None
    # A profile of its own, so that it also works while LibreOffice is open.
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([office, f"-env:UserInstallation={Path(profile).as_uri()}", "--headless", "--convert-to", "pdf",
                        "--outdir", str(docx.parent.resolve()), str(docx.resolve())], check=True, capture_output=True, timeout=180)
    pdf = docx.with_suffix(".pdf")
    return pdf if pdf.exists() else None


WORD = re.compile(r"[^\W_](?:[\w.+#&'’/-]*[\w+#])?")
NUMBER = re.compile(r"\d+(?:[.,]\d+)*")
SCAFFOLD = re.compile(r"\[(?!\s*\])[^\]\n]*\](?!\()|\b(?:TODO|TBC|XX+|Lorem ipsum)\b|\b(?:X|N)%")
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
HOLLOW = ["results-driven", "results-oriented", "proven track record", "passionate about", "dynamic professional", "team player", "go-getter",
          "detail-oriented", "hard-working", "hardworking", "self-starter", "leveraged", "leveraging", "spearheaded", "synergy", "fast-paced environment",
          "esteemed", "valuable asset", "strong interest", "thrilled", "aligns perfectly", "perfect fit", "responsible for", "think outside the box"]


def numbers(text):
    return {n.replace(",", "") for n in NUMBER.findall(text)}


def names(text):
    """Words written like a name or a tool: a capital that does not open a sentence, or a mark such as C++ or SAP."""
    found = {}
    for sentence in re.split(r"(?<=[.!?:;])\s+|\n", text):
        for i, m in enumerate(WORD.finditer(sentence)):
            word = m[0]
            if word != "I" and not re.match(r"I['’]", word) and any(c.isalpha() for c in word) and (any(c.isupper() for c in word[1:]) or re.search(r"[+#]", word) or (i and word[0].isupper())):
                found.setdefault(word.lower(), word)
    return found


def check(source, record=None, posting=None):
    """What a person should look at before sending: [(heading, [items])]."""
    blocks, found = parse(source), []
    said = "\n".join(plain(text) for _, text in blocks)
    letter = not any(kind == "section" for kind, _ in blocks)
    scaffold = sorted({m[0] for m in SCAFFOLD.finditer("\n".join(text for _, text in blocks))})
    if scaffold:
        found.append(("Left to fill in", scaffold))
    if record is not None:
        # Headings such as "Work Experience" are not claims, and neither is a letter's date.
        lines = [plain(text) for kind, text in blocks if kind != "section" and not (letter and re.fullmatch(r"\W*\d{1,2}\s+\w+\s+\d{4}|\w+\s+\d{1,2},\s+\d{4}", text))]
        known = plain(CONTROL.sub("", record)) + "\n" + (posting or "")
        claims = "\n".join(re.sub(r"^Dear (Hiring Manager|Sir or Madam)\b", "", line) for line in lines)
        own = numbers(claims) - numbers(plain(record))
        if own:
            found.append(("Numbers that the record does not contain", [next(line for line in lines if n in numbers(line)) + f"   <- {n}" for n in sorted(own)]))
        have = {m[0].lower() for m in WORD.finditer(known)}
        for month in MONTHS:  # Mar and March are the same claim
            if have & {month, month[:3], month[:4]}:
                have |= {month, month[:3], month[:4]}
        new = [word for key, word in names(claims).items() if key not in have and not all(p in have for p in re.split(r"[-/&]", key) if p)]
        if new:
            found.append(("Names and tools that the record does not contain", sorted(new)))
    hollow = [phrase for phrase in HOLLOW if re.search(rf"\b{re.escape(phrase)}\b", said, re.I)]
    if hollow:
        found.append(("Phrases that anyone could write", hollow))
    count = len(WORD.findall(said))
    if letter and count > 420:
        found.append(("Length", [f"{count} words; a letter reads best at 250 to 350"]))
    elif not letter and count > 1000:
        found.append(("Length", [f"{count} words; more than about 1,000 seldom fits two pages"]))
    long = [plain(text) for kind, text in blocks if kind == "bullet" and len(WORD.findall(plain(text))) > 40]
    if long:
        found.append(("Lines of more than 40 words", long))
    return found


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    b = commands.add_parser("build", help="make the Word file")
    b.add_argument("source", type=Path)
    b.add_argument("target", type=Path)
    b.add_argument("--page", choices=PAGES, default="a4")
    b.add_argument("--font", default="Calibri")
    b.add_argument("--size", type=float, default=10.5)
    b.add_argument("--lang", default="en-GB")
    b.add_argument("--pdf", action="store_true")
    c = commands.add_parser("check", help="list claims to confirm")
    c.add_argument("source", type=Path)
    c.add_argument("--record", type=Path)
    c.add_argument("--posting", type=Path)
    args = parser.parse_args(argv)
    read = lambda path: path.read_text(encoding="utf-8-sig") if path else None
    try:
        if args.command == "check":
            found = check(read(args.source), read(args.record), read(args.posting))
            for heading, items in found:
                print(f"{heading}:")
                print("".join(f"  - {item}\n" for item in items))
            if args.record is None:
                print("No --record given, so the facts were not checked.")
            if not found:
                print("Nothing found. This does not prove that the text is true: the person still has to read it.")
            return 1 if found else 0
        if args.target.suffix.lower() != ".docx":
            raise ValueError("The target must end in .docx; add --pdf for a PDF as well.")
        if not 10 <= args.size <= 14:
            raise ValueError("Use a text size from 10 to 14.")
        build(read(args.source), args.target, args.page, args.font, args.size, args.lang)
        print(f"Made {args.target}")
        if args.pdf:
            pdf = to_pdf(args.target)
            print(f"Made {pdf}" if pdf else "No PDF: LibreOffice was not found. Export it from Word or Google Docs.")
        return 0
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
