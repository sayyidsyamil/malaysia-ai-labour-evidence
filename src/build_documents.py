import html
import re
from pathlib import Path

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output/pdf"
STYLES = getSampleStyleSheet()
STYLES.add(ParagraphStyle(name="DraftTitle", fontName="Helvetica-Bold", fontSize=20, leading=23, textColor=colors.HexColor("#19364b"), spaceAfter=12))
STYLES.add(ParagraphStyle(name="DraftHeading", fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=colors.HexColor("#007d87"), spaceBefore=9, spaceAfter=7, keepWithNext=True))
STYLES.add(ParagraphStyle(name="DraftBody", fontName="Helvetica", fontSize=10.5, leading=14.5, alignment=TA_LEFT, spaceAfter=7))
STYLES.add(ParagraphStyle(name="DraftSmall", parent=STYLES["DraftBody"], fontSize=8, leading=10.3, spaceAfter=5))


def markup(text):
    escaped = html.escape(text, quote=False)
    escaped = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<link href="\2" color="#007d87">\1</link>', escaped)
    escaped = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", escaped)
    return re.sub(r"`([^`]+)`", r'<font name="Courier">\1</font>', escaped)


def footer(canvas, document):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#ccd7db"))
    canvas.line(18 * mm, 16 * mm, A4[0] - 18 * mm, 16 * mm)
    canvas.setFillColor(colors.HexColor("#53636d"))
    canvas.setFont("Helvetica", 7.5)
    canvas.drawString(18 * mm, 11.5 * mm, "AI-assisted working draft | Evidence cutoff: 2 December 2026 | Not submitted")
    canvas.drawRightString(A4[0] - 18 * mm, 11.5 * mm, str(document.page))
    canvas.restoreState()


def build(source, expected_pages):
    content = source.read_text()
    story = []
    lines = content.splitlines()
    cursor = 0
    while cursor < len(lines):
        line = lines[cursor].strip()
        if not line:
            cursor += 1
            continue
        if line == "<!-- pagebreak -->":
            story.append(PageBreak())
        elif line.startswith("# "):
            story.append(Paragraph(markup(line[2:]), STYLES["DraftTitle"]))
        elif line.startswith("## "):
            story.append(Paragraph(markup(line[3:]), STYLES["DraftHeading"]))
        elif line.startswith("### "):
            story.append(Paragraph(markup(line[4:]), STYLES["DraftHeading"]))
        elif line.startswith("!["):
            match = re.fullmatch(r"!\[(.*?)\]\((.*?)\)", line)
            image = Image(str((source.parent / match.group(2)).resolve()))
            ratio = image.imageHeight / image.imageWidth
            image.drawWidth = A4[0] - 36 * mm
            image.drawHeight = image.drawWidth * ratio
            story.extend([image, Spacer(1, 4 * mm)])
        elif line.startswith("|"):
            table_rows = []
            while cursor < len(lines) and lines[cursor].strip().startswith("|"):
                cells = [cell.strip() for cell in lines[cursor].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", cell.replace(" ", "")) for cell in cells):
                    table_rows.append([Paragraph(markup(cell), STYLES["DraftSmall"]) for cell in cells])
                cursor += 1
            table = Table(table_rows, colWidths=[(A4[0] - 36 * mm) * weight for weight in (0.58, 0.21, 0.21)], hAlign="LEFT")
            table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e7f0f2")), ("LINEBELOW", (0, 0), (-1, 0), 0.5, colors.HexColor("#9ab4be")), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOTTOMPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 7)]))
            story.extend([table, Spacer(1, 4 * mm)])
            continue
        else:
            paragraph = [line]
            while cursor + 1 < len(lines) and lines[cursor + 1].strip():
                if lines[cursor + 1].startswith(("#", "|", "![", "<!--")):
                    break
                cursor += 1
                paragraph.append(lines[cursor].strip())
            text = " ".join(paragraph)
            small = text.startswith(("Figure ", "Source:", "[1]", "[2]", "[3]", "[4]", "[5]", "[6]"))
            story.append(Paragraph(markup(text), STYLES["DraftSmall" if small else "DraftBody"]))
        cursor += 1
    destination = OUTPUT / f"{source.stem}.pdf"
    document = SimpleDocTemplate(str(destination), pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm, topMargin=17 * mm, bottomMargin=22 * mm, title=lines[0][2:], author="AI-assisted working draft for author review")
    document.build(story, onFirstPage=footer, onLaterPages=footer)
    reader = PdfReader(destination)
    if len(reader.pages) != expected_pages:
        raise ValueError(f"{destination.name}: expected {expected_pages} pages, got {len(reader.pages)}")
    for page in reader.pages:
        if "AI-assisted working draft" not in page.extract_text():
            raise ValueError("Missing draft-status footer")
    print(f"Built {destination.relative_to(ROOT)}: {len(reader.pages)} pages")


if __name__ == "__main__":
    OUTPUT.mkdir(parents=True, exist_ok=True)
    build(ROOT / "docs/sample-1-policy-brief.md", 4)
    build(ROOT / "docs/sample-2-technical-memo.md", 2)
