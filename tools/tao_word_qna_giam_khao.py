# -*- coding: utf-8 -*-
"""Xuất file Word (.docx) cho Bộ Câu hỏi & Trả lời Ban Giám khảo (theo từng mức độ).
Đọc trực tiếp từ `Q_AND_A_BAN_GIAM_KHAO.md` để bảo đảm đồng bộ 100% một nguồn duy nhất.
Phong cách văn bản chuyên nghiệp: Times New Roman, nền trắng, không tô màu sặc sỡ.
"""

from pathlib import Path
import re
import sys

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

GOC = Path(__file__).resolve().parent.parent
MD_SRC = GOC / "Q_AND_A_BAN_GIAM_KHAO.md"
FILE_OUT_GOC = GOC / "Bo_Cau_Hoi_Va_Tra_Loi_Ban_Giam_Khao_MediTrace.docx"
FILE_OUT_DOCS = GOC / "docs" / "tai-lieu" / "Bo_Cau_Hoi_Va_Tra_Loi_Ban_Giam_Khao_MediTrace.docx"

PHONG = "Times New Roman"
MAU_CHU = RGBColor(0x11, 0x18, 0x27)
MAU_PHU = RGBColor(0x4B, 0x55, 0x63)
MAU_NHAN = RGBColor(0x1E, 0x29, 0x3B)


def dat_font_run(run, ten=PHONG, co=11.5, dam=False, nghieng=False, mau=MAU_CHU):
    run.font.name = ten
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.rFonts
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), ten)
    rFonts.set(qn("w:hAnsi"), ten)
    rFonts.set(qn("w:cs"), ten)
    run.font.size = Pt(co)
    run.bold = dam
    run.italic = nghieng
    run.font.color.rgb = mau


def lam_sach_markdown(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("$\\rightarrow$", "→").replace("\\rightarrow", "→")
    text = text.replace("$\\ge$", "≥").replace("\\ge", "≥")
    text = text.replace("$\\le$", "≤").replace("\\le", "≤")
    text = text.replace("$\\neq$", "≠").replace("\\neq", "≠")
    text = text.replace("$\\cap$", "∩").replace("\\cap", "∩")
    return text


def viet_rich(p, text: str, dam=False, nghieng=False, co=11.5, mau=MAU_CHU):
    text = lam_sach_markdown(text)
    for part in re.split(r"(\*\*.*?\*\*|\*[^*\n]+\*|`[^`]+`)", text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2])
            dat_font_run(r, PHONG, co, dam=True, nghieng=nghieng, mau=mau)
        elif part.startswith("*") and part.endswith("*"):
            r = p.add_run(part[1:-1])
            dat_font_run(r, PHONG, co, dam=dam, nghieng=True, mau=mau)
        elif part.startswith("`") and part.endswith("`"):
            r = p.add_run(part[1:-1])
            dat_font_run(r, "Consolas", max(co - 1.5, 8.5), dam=dam, nghieng=nghieng, mau=MAU_NHAN)
        else:
            r = p.add_run(part)
            dat_font_run(r, PHONG, co, dam=dam, nghieng=nghieng, mau=mau)


def them_duong_ke_duoi(p, mau_hex="334155", sz="8"):
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), sz)
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), mau_hex)
    pBdr.append(bottom)
    pPr.append(pBdr)


def them_vach_trai(p, mau_hex="94A3B8"):
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "12")
    left.set(qn("w:space"), "8")
    left.set(qn("w:color"), mau_hex)
    pBdr.append(left)
    pPr.append(pBdr)


def them_header_footer(doc):
    section = doc.sections[0]
    section.different_first_page_header_footer = True

    hp = section.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr = hp.add_run("MediTrace Sentinel — Bộ Câu hỏi & Trả lời Ban Giám khảo (Theo từng mức độ)")
    dat_font_run(hr, PHONG, 9.0, nghieng=True, mau=MAU_PHU)

    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr1 = fp.add_run("Trang ")
    dat_font_run(fr1, PHONG, 9.0, mau=MAU_PHU)
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    fp._p.append(fld)


def tao_word_qna():
    md_text = MD_SRC.read_text(encoding="utf-8")
    lines = md_text.splitlines()

    doc = docx.Document()
    for s in doc.sections:
        s.top_margin = Inches(0.75)
        s.bottom_margin = Inches(0.75)
        s.left_margin = Inches(0.85)
        s.right_margin = Inches(0.85)
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)

    them_header_footer(doc)

    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        if not stripped or stripped == "---":
            i += 1
            continue

        # Khoi ma ASCII luong xu ly
        if stripped.startswith("```"):
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i].rstrip())
                i += 1
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = tbl.cell(0, 0)
            cell.width = Inches(6.55)
            tcPr = cell._tc.get_or_add_tcPr()
            shd = OxmlElement("w:shd")
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"), "F8FAFC")
            tcPr.append(shd)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.1
            r = p.add_run("\n".join(code_lines))
            dat_font_run(r, "Consolas", 8.4, mau=MAU_NHAN)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
            i += 1
            continue

        # Tieu de cap 1 (# )
        if line.startswith("# "):
            title = line[2:].strip()
            p = doc.add_paragraph()
            if title.startswith("PHẦN "):
                p.paragraph_format.space_before = Pt(14)
                p.paragraph_format.space_after = Pt(6)
                p.paragraph_format.keep_with_next = True
                viet_rich(p, title, dam=True, co=13.5, mau=MAU_NHAN)
                them_duong_ke_duoi(p, mau_hex="334155", sz="8")
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(3)
                viet_rich(p, title, dam=True, co=15.0, mau=MAU_NHAN)
            i += 1
            continue

        # Tieu de cap 2 (## )
        if line.startswith("## "):
            sub = line[3:].strip()
            p = doc.add_paragraph()
            if sub.startswith("DỰ ÁN:"):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_after = Pt(8)
                viet_rich(p, sub, nghieng=True, co=10.5, mau=MAU_PHU)
                them_duong_ke_duoi(p, mau_hex="1E293B", sz="10")
            else:
                p.paragraph_format.space_before = Pt(10)
                p.paragraph_format.space_after = Pt(4)
                p.paragraph_format.keep_with_next = True
                viet_rich(p, sub, dam=True, co=12.5, mau=MAU_NHAN)
            i += 1
            continue

        # Tieu de cau hoi (### )
        if line.startswith("### "):
            q = line[4:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(9)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            viet_rich(p, q, dam=True, co=11.5, mau=MAU_NHAN)
            i += 1
            continue

        # Trich dan (> )
        if stripped.startswith(">"):
            q_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.18)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.18
            them_vach_trai(p)
            for idx_q, ql in enumerate(q_lines):
                if idx_q > 0:
                    p.add_run("\n")
                viet_rich(p, ql, co=10.8, mau=MAU_CHU)
            continue

        # Danh sach (* , - , hoac 1. )
        m_ul = re.match(r"^(\s*)[*-]\s+(.*)$", line)
        m_ol = re.match(r"^(\s*)(\d+\.)\s+(.*)$", line)
        if m_ul:
            indent_spaces = len(m_ul.group(1))
            content = m_ul.group(2).strip()
            p = doc.add_paragraph(style="List Bullet")
            if indent_spaces >= 2:
                p.paragraph_format.left_indent = Inches(0.48)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.18
            viet_rich(p, content, co=11.0, mau=MAU_CHU)
            i += 1
            continue

        if m_ol:
            indent_spaces = len(m_ol.group(1))
            num = m_ol.group(2)
            content = m_ol.group(3).strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.45 if indent_spaces >= 2 else 0.25)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.18
            r_num = p.add_run(f"{num} ")
            dat_font_run(r_num, PHONG, 11.0, dam=True, mau=MAU_NHAN)
            viet_rich(p, content, co=11.0, mau=MAU_CHU)
            i += 1
            continue

        # Doan van thuong
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.18
        viet_rich(p, stripped, co=11.2, mau=MAU_CHU)
        i += 1

    for target in (
        FILE_OUT_GOC,
        FILE_OUT_DOCS,
        Path.home() / "Downloads" / FILE_OUT_GOC.name,
        Path.home() / "Desktop" / FILE_OUT_GOC.name,
    ):
        try:
            doc.save(str(target))
        except Exception as e:
            print(f"Luu {target}: {e}")
    print(f"Da xuat xong file Word Q&A sach, dong bo tai:\n-> {FILE_OUT_GOC}\n-> {FILE_OUT_DOCS}")


if __name__ == "__main__":
    tao_word_qna()
