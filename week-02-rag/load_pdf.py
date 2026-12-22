from pypdf import PdfReader

reader = PdfReader("week-02-rag/docs/data_analyst_handbook.pdf")
print(len(reader.pages))

for i, page in enumerate(reader.pages, start=1):
    text = page.extract_text()
    print("page", i)
    print(text[:80])
