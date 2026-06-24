import fitz
import pandas as pd
from pathlib import Path

papers_dir = Path("knowledge_base/papers")

rows = []

for pdf_file in papers_dir.glob("*.pdf"):

    try:

        doc = fitz.open(pdf_file)

        text = ""

        for page in doc:
            text += page.get_text()

        rows.append(
            {
                "filename": pdf_file.name,
                "text": text[:50000]
            }
        )

        print(f"Processed: {pdf_file.name}")

    except Exception as e:

        print(f"Failed: {pdf_file.name}")
        print(e)

df = pd.DataFrame(rows)

df.to_csv(
    "knowledge_base/processed/papers.csv",
    index=False
)

print()
print("Knowledge Base Created")
print(f"Papers: {len(df)}")
