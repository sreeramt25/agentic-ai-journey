from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store = Chroma(
    collection_name="lc_demo",
    embedding_function=embeddings,
    persist_directory="week-02-rag/lc_chroma_db",
)

retriever = vector_store.as_retriever(search_kwargs={"k": 2})

docs = retriever.invoke("How do I combine two tables?")

print(len(docs))
for doc in docs:
    print(doc.metadata["topic"], "|", doc.page_content)