from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store = Chroma(
    collection_name="lc_demo",
    embedding_function=embeddings,
    persist_directory="week-02-rag/lc_chroma_db",
)

docs = [
    Document(page_content="A JOIN combines rows from two tables.", metadata={"topic": "join"}),
    Document(page_content="GROUP BY groups rows that have the same value.", metadata={"topic": "group_by"}),
    Document(page_content="Virat Kohli is a famous Indian cricketer.", metadata={"topic": "cricket"}),
]

vector_store.add_documents(docs, ids=["d1", "d2", "d3"])

results1 = vector_store.similarity_search_with_score("How do I combine two tables?", k=2)
results2 = vector_store.similarity_search_with_score("Who is a well-known cricket player?",k=1)


for doc, score in results1:
    print(round(score, 2), doc.page_content)

for doc, score in results2:
    print(round(score, 2), doc.page_content)