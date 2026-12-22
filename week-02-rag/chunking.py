def chunk_text(text,chunk_size,overlap):
    chunks=[]
    step = chunk_size - overlap
    for start in range(0,len(text),step):
        chunk = text[start: start+chunk_size].strip()
        if chunks:
            chunks.append(chunk)
    return chunks


def chunk_by_paragraph(text):
    chunks=[]
    for para in text.split("\n\n"):
        para = para.strip()
        if para:
            chunks.append(para)
    return chunks


with open('week-02-rag/docs/sql_notes.txt','r',encoding='utf-8') as f:
    text = f.read()


print("=== Character chunking ===")
chunks = chunk_text(text,200,50)
print(len(chunks))
for i,chunk in enumerate(chunks,start=1):
    print(i,'-->',chunk)
    print(20*'-')

print("=== Paragraph chunking ===")
para_chunks = chunk_by_paragraph(text)
print(len(para_chunks))
for i, chunk in enumerate(para_chunks, start=1):
    print(i,'-->',chunk)
    print(20*'-')