"""Generate synthetic tech pack documents for testing."""
import fitz
from docx import Document
import os

os.makedirs("data", exist_ok=True)

TECHPACK_1 = """TECH PACK - STYLE SPECIFICATION SHEET
Style Name: Men's Classic Pique Polo
Style Number: MCP-2024-001
Buyer: Northwind Apparel Co.
Season: Spring/Summer 2025

FABRIC BILL OF MATERIALS (BOM)
- Main Fabric: 100% Cotton Pique, 220 GSM, Navy
- Collar/Cuff: 1x1 """


TECHPACK_2 = """GARMENT TECHNICAL PACKAGE
Style Name: Women's High-Waist Slim Jeans
Buyer: Aurora Fashion Group
Season: Fall/Winter 2025

MATERIALS / BOM
- Body: 98% Cotton, 2% Elastane Denim, 11 oz, Indigo
- Pocketing: 100% Cotton Twill, White
- Thread: Spun Polyester, Tex 40
- Trims: YKK Zipper 5in Antique Brass; Shank Button
- Rivets: Copper, 6 pcs

CONSTRUCTION OPERATIONS
1. Overlock side seams
2. Attach waistband
3. Set zipper fly
4. Att"""

TECHPACK_3 = """TECH SPEC
Style: Kids Fleece Hoodie
Buyer: (TBD - pending confirmation)
Season: Winter 2025

FABRIC
- Body Fabric: Cotton/Poly Fleece
- Hood Lining: not specified
- Drawcord: Flat cord, color TBD

OPERATIONS
- Attach hood
- Set sleeves
- Kangaroo pocket attach
- Hem bottom with coverstitch
"""

# ---------- Helper functions ----------
def make_pdf(text, filename):
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((50, 50), text, fontsize=9)
    doc.save(filename)
    doc.close()
  
def make_docx(text, filename):
    doc = Document()
    for line in text.split("\n"):
        doc.add_paragraph(line)
    doc.save(filename)


if __name__ == "__main__":
    make_pdf(TECHPACK_1, "data/techpack_01.pdf")
    make_docx(TECHPACK_2, "data/techpack_02.docx")
    make_pdf(TECHPACK_3, "data/techpack_03.pdf")
    print("✅ Created 3 synthetic tech packs in data/") 