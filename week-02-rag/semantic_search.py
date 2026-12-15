from dotenv import load_dotenv
from openai import OpenAI
import numpy as np

load_dotenv()
client = OpenAI()

question = "How do I filter data in SQL?"

documents= ["WHERE filters rows before grouping in SQL.","HAVING filters groups after GROUP BY.",
"VLOOKUP finds a value in an Excel table.",
"Power BI dashboards show data visually.",
"Trichy is famous for the Rockfort temple."]

doc_vectors= []

def get_embedding(text):
    response = client.embeddings.create(model="text-embedding-3-small", input=text)
    vector = response.data[0].embedding
    return vector

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    sim =  np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    return sim
for text in documents:
    doc_vectors.append(get_embedding(text))


def search(question, top_k=2):
    question_vector = get_embedding(question)
    results = []
    for doc, vec in zip(documents, doc_vectors):
        score = cosine_similarity(question_vector, vec)
        results.append((score, doc))
    results = sorted(results, reverse=True)
    return results[:top_k]


for score, doc in search("How do I filter data in SQL?"):
    print(round(score, 3), doc)

print("---")

for score, doc in search("Which tool makes charts?"):
    print(round(score, 3), doc)