"""Build one Word draft of the thesis from the chapter markdown files.

Usage (from the repo root or from texts/):
    python texts/build_draft.py

What it does:
  1. Concatenates the source files in thesis order (FILES below) and adds
     "[to be written]" placeholders for chapters that do not exist yet.
  2. Turns "<!-- ASK ARMINA: ... -->" and "<!-- REDRAW FIGURE ... -->" comments
     into visible, highlighted notes; drops every other HTML comment.
  3. Turns "<!-- pagebreak -->" into a page break and "<!-- TOC -->" into a
     Word table of contents (Word asks to update fields when the file opens).
  4. Cuts each file at "<!-- BUILD: END" (old reference lists etc.).
  5. Numbers the headings itself (same scheme pandoc uses) and checks every
     "Section x.y" / "Chapter n" cross-reference against the real numbers.
  6. Writes texts/word_exports/Thesis_draft_<date>.docx with the formatting of
     the NBU example theses: A4, Times New Roman 12 pt, 1.5 spacing, 2.5 cm margins.

The chapter files stay the source; never edit the .docx and copy back by hand.
"""

import datetime
import io
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "word_exports")
BUILD_DIR = os.path.join(HERE, "_build")

# Thesis order. Each entry: (file, options)
FILES = [
    ("_00.0.front_matter.md", {}),
    ("_00.introduction.md", {"unnumbered_h1": True}),
    ("_01.1.gaze_cueing.md", {}),
    ("_01.3.sense_of_agency.md", {}),
    ("_01.5.rationale.md", {}),
    # Experiment chapters are written with "# Experiment n" at the top; shift_headings
    # moves them one level down so they sit under "# Experiments" from the Rationale file.
    ("stat_results/exp1_results_v1.2.md", {"shift_headings": 1}),
    ("stat_results/exp2_results_v1.md", {"shift_headings": 1}),
    ("stat_results/exp3_results_v1.md", {"shift_headings": 1}),
    ("stat_results/cross_exp_results_v1.md", {"shift_headings": 1}),
]

# Placeholders appended after the last file. (level, title)
PLACEHOLDERS = [
    (1, "General Discussion"),
    (1, "Conclusion"),
    (1, "References {.unnumbered}"),
]

NOTE_PREFIXES = ("ASK ARMINA", "REDRAW FIGURE")

PAGEBREAK = '```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```'
TOC = (
    '```{=openxml}\n'
    '<w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>Table of Contents</w:t></w:r></w:p>\n'
    '<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
    '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
    '<w:r><w:t>Right-click here and choose "Update Field" to build the table of contents.</w:t></w:r>'
    '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>\n'
    '```'
)


def note_block(text):
    """A visible, highlighted note for the supervisor."""
    text = " ".join(text.split())
    return '::: {custom-style="Supervisor note"}\n[' + text + "]\n:::"


def process_comments(md):
    def repl(m):
        body = m.group(1).strip()
        if body == "pagebreak":
            return PAGEBREAK
        if body == "TOC":
            return TOC
        if body.startswith(NOTE_PREFIXES):
            if body.startswith("ASK ARMINA"):
                body = "Question for Armina" + body[len("ASK ARMINA"):]
            else:
                body = "Note: " + body
            return note_block(body)
        return ""
    md = re.sub(r"<!--(.*?)-->", repl, md, flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", md)


def load(fname, opts):
    with io.open(os.path.join(HERE, fname), encoding="utf-8") as f:
        md = f.read()
    cut = md.find("<!-- BUILD: END")
    if cut != -1:
        md = md[:cut]
    if opts.get("unnumbered_h1"):
        md = re.sub(r"^(# [^\n{]+?)\s*$", r"\1 {.unnumbered}", md, count=1, flags=re.M)
    shift = opts.get("shift_headings", 0)
    if shift:
        md = re.sub(r"^(#{1,6})(?=\s)", lambda m: m.group(1) + "#" * shift, md, flags=re.M)
    # Images are referenced relative to the file's own folder; make them relative to texts/.
    folder = os.path.dirname(fname)
    if folder:
        md = re.sub(r"!\[([^\]]*)\]\((?!https?:|/)([^)]+)\)",
                    lambda m: "![%s](%s/%s)" % (m.group(1), folder, m.group(2)), md)
    return md.strip() + "\n"


def number_headings(md):
    """Return [(number, level, title)] for numbered headings (pandoc scheme)."""
    counters = [0] * 6
    out = []
    in_code = False
    for line in md.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
        if not m:
            continue
        level = len(m.group(1))
        title = m.group(2)
        if "{.unnumbered}" in title or "{-}" in title:
            continue
        counters[level - 1] += 1
        for i in range(level, 6):
            counters[i] = 0
        num = ".".join(str(c) for c in counters[:level])
        out.append((num, level, title))
    return out


def check_refs(md, heads):
    nums = {n for n, _, _ in heads}
    chapters = {n for n, lvl, _ in heads if lvl == 1}
    problems = []
    for m in re.finditer(r"\bSections? (\d+(?:\.\d+)*)", md):
        if m.group(1) not in nums:
            problems.append("Section " + m.group(1))
    for m in re.finditer(r"\bChapter (\d+)\b", md):
        if m.group(1) not in chapters:
            problems.append("Chapter " + m.group(1))
    return problems


def make_reference_docx(path):
    """Pandoc's default reference.docx, restyled like the NBU examples."""
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
    from docx.enum.style import WD_STYLE_TYPE
    from docx.shared import Pt, Cm, RGBColor

    subprocess.run(["pandoc", "-o", path, "--print-default-data-file", "reference.docx"], check=True)
    doc = Document(path)
    for sec in doc.sections:
        sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(2.5)

    black = RGBColor(0, 0, 0)
    for st in doc.styles:
        if st.type not in (WD_STYLE_TYPE.PARAGRAPH, WD_STYLE_TYPE.CHARACTER):
            continue
        st.font.name = "Times New Roman"
        rpr = st.element.get_or_add_rPr()
        rfonts = rpr.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts")
        if rfonts is not None:
            for a in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
                rfonts.attrib.pop("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}" + a, None)
            for a in ("ascii", "hAnsi", "cs", "eastAsia"):
                rfonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}" + a, "Times New Roman")
        if st.name.startswith("Heading") or st.name in ("Title", "TOC Heading"):
            st.font.color.rgb = black

    def para(name, size, bold=False, italic=False, space_after=6, spacing=1.5, align=None, before=0):
        st = doc.styles[name]
        st.font.size = Pt(size)
        st.font.bold = bold
        st.font.italic = italic
        pf = st.paragraph_format
        pf.line_spacing = spacing
        pf.space_after = Pt(space_after)
        pf.space_before = Pt(before)
        if align is not None:
            pf.alignment = align

    J = WD_ALIGN_PARAGRAPH.JUSTIFY
    for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
        if name in [s.name for s in doc.styles]:
            para(name, 12, space_after=6, align=J)
    para("Heading 1", 18, bold=True, space_after=12, before=24, spacing=1.15)
    para("Heading 2", 14, bold=True, space_after=6, before=18, spacing=1.15)
    para("Heading 3", 12, bold=True, space_after=6, before=12, spacing=1.15)
    para("Heading 4", 12, bold=True, italic=True, space_after=6, before=12, spacing=1.15)
    doc.styles["Heading 1"].paragraph_format.page_break_before = True
    if "Image Caption" in [s.name for s in doc.styles]:
        para("Image Caption", 11, italic=False, space_after=12, spacing=1.0)

    names = [s.name for s in doc.styles]
    if "Title page" not in names:
        st = doc.styles.add_style("Title page", WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = doc.styles["Normal"]
    st = doc.styles["Title page"]
    st.font.size = Pt(14)
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    st.paragraph_format.space_after = Pt(24)

    if "Figure caption" not in names:
        st = doc.styles.add_style("Figure caption", WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = doc.styles["Normal"]
    st = doc.styles["Figure caption"]
    st.font.size = Pt(10)
    st.paragraph_format.line_spacing = 1.0
    st.paragraph_format.space_before = Pt(0)
    st.paragraph_format.space_after = Pt(12)
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    if "Supervisor note" not in names:
        st = doc.styles.add_style("Supervisor note", WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = doc.styles["Normal"]
    st = doc.styles["Supervisor note"]
    st.font.size = Pt(10)
    st.font.color.rgb = RGBColor(0xA0, 0x00, 0x00)
    st.paragraph_format.line_spacing = 1.0
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    shd = st.element.get_or_add_pPr()
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear")
    s.set(qn("w:color"), "auto")
    s.set(qn("w:fill"), "FFF2CC")
    shd.append(s)
    doc.save(path)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(BUILD_DIR, exist_ok=True)

    parts = [load(f, o) for f, o in FILES]
    for level, title in PLACEHOLDERS:
        parts.append("#" * level + " " + title + "\n\n[To be written.]\n")
    md = "\n\n".join(parts)
    md = process_comments(md)

    heads = number_headings(md)
    problems = check_refs(md, heads)
    print("Numbered headings:")
    for n, lvl, t in heads:
        if lvl <= 3:
            print("  " + "  " * (lvl - 1) + n + "  " + t)
    if problems:
        print("\nWARNING - cross-references with no matching heading:")
        for p in sorted(set(problems)):
            print("  " + p)
    else:
        print("\nAll Section/Chapter cross-references match a heading.")

    src = os.path.join(BUILD_DIR, "thesis_draft.md")
    with io.open(src, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)

    ref = os.path.join(BUILD_DIR, "reference.docx")
    make_reference_docx(ref)

    date = datetime.date.today().isoformat()
    out = os.path.join(OUT_DIR, "Thesis_draft_%s.docx" % date)
    cmd = ["pandoc", src, "-f", "markdown", "-t", "docx", "-o", out,
           "--reference-doc", ref, "--number-sections", "--resource-path", HERE]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr)
        sys.exit(1)
    if r.stderr.strip():
        print(r.stderr)
    print("\nWrote " + out)


if __name__ == "__main__":
    main()
