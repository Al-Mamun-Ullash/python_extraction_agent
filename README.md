# Document Extraction Agent — Week 3

A document intelligence agent that reads synthetic garment tech packs (PDF/DOCX), extracts structured data using Claude, and outputs JSON.

## Features
- PDF extraction with PyMuPDF
- Word extraction with python-docx
- Structured field extraction via Claude API
- Missing/ambiguous field flagging

## Extracted Fields
- Style name
- Buyer
- Fabric BOM
- Construction operations
- Missing/ambiguous fields

## Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

Add your key to `.env`: