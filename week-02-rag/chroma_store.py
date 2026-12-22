from openai import OpenAI
from dotenv import load_dotenv
import chromadb
from pypdf import PdfReader



load_dotenv()

openai_client = OpenAI()
chroma_client = chromadb.PersistentClient(path="week-02-rag/chroma_db")
collection = chroma_client.get_or_create_collection(name="sql_notes")

def get_embedding(chunk):
    response = openai_client.embeddings.create(
            model="text-embedding-3-small",
            input= chunk
        )
    vector = response.data[0].embedding
    return vector

def chunking(text):
    chunks=[]
    paragraph = text.split('\n\n')
    for para in paragraph:
        para = para.strip()
        if para:
            chunks.append(para)
    return chunks

if collection.count() == 0:
    print("Storing chunks...")

    ids = []
    documents = []
    embeddings = []
    metadatas = []

    with open("week-02-rag/docs/sql_notes.txt", "r", encoding = 'utf-8') as f:
        text = f.read()

    documents = chunking(text)

    for number, chunk in enumerate(documents, start=1):
        ids.append(f'chunk-{number}')
        vector = get_embedding(chunk)
        embeddings.append(vector)
        metadatas.append({"source": "sql_notes.txt"})

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    reader = PdfReader("week-02-rag/docs/data_analyst_handbook.pdf")

    pdf_ids = []
    pdf_documents = []
    pdf_embeddings = []
    pdf_metadatas = []


    for page_number, page_text in enumerate(reader.pages , start=1):
        text = page_text.extract_text() or ""
        text = text.strip()
        if not text :
            continue
        vector = get_embedding(text)
        pdf_ids.append(f"pdf-{page_number}")
        pdf_metadatas.append({"source": "data_analyst_handbook.pdf", "page": page_number})
        pdf_documents.append(text)
        pdf_embeddings.append(vector)

    collection.add(
        ids=pdf_ids,
        documents=pdf_documents,
        embeddings=pdf_embeddings,
        metadatas=pdf_metadatas
    )
else:
    print("Already stored.")

question = "How do I combine two tables?"
question_vector = get_embedding(question)

results = collection.query(query_embeddings=[question_vector], n_results=3)


found_documents = results["documents"][0]
found_distances = results["distances"][0]
found_metadatas = results["metadatas"][0]

for document, distance, metadata in zip(found_documents, found_distances,found_metadatas):
    print(metadata["source"], round(distance, 3), document[:80])
