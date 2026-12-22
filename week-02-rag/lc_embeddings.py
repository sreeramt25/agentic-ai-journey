from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector = embeddings.embed_query("What is a SQL JOIN?")
print(type(vector).__name__)
print(len(vector))

vectors = embeddings.embed_documents(["GROUP BY groups rows.", "WHERE filters rows."])
print(len(vectors))
print(len(vectors[0]))