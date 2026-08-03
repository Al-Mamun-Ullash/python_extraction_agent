"""Run extraction on all tech packs and save JSON outputs."""
import os, json
from readers import read_document
from extractor import extract_fields

os.makedirs("outputs", exist_ok=True)

DOCUMENTS = ["data/techpack_01.pdf", "data/techpack_02.docx", "data/techpack_03.pdf"]


def process_document(filepath):
    print(f"\nProcessing: {filepath}")
    text = read_document(filepath)
    result = extract_fields(text)
    name = os.path.splitext(os.path.basename(filepath))[0]
    out_path = f"outputs/{name}.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"Saved: {out_path}")
    return result

if __name__ == "__main__":
    for doc in DOCUMENTS:
        try:
            process_document(doc)
        except Exception as e:
            print(f"Error processing {doc}: {e}")
    print("\nAll documents processed! Check the outputs/ folder.")