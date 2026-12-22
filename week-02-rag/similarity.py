from dotenv import load_dotenv
from openai import OpenAI
import numpy as np

load_dotenv()
client = OpenAI()

def get_embedding(text):
    response = client.embeddings.create(model="text-embedding-3-small", input=text)
    vector = response.data[0].embedding
    return vector

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    sim =  np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    return sim

s1 = "How do I filter rows in SQL?"
s2 = "Which clause is used to filter records?"
s3 = "Best biryani in Trichy"
v1 = get_embedding(s1)
v2 = get_embedding(s2)
v3 = get_embedding(s3)

print("s1 vs s2:",round(cosine_similarity(v1, v2), 2))
print("s1 vs s3:",round(cosine_similarity(v1, v3), 2))
print("s2 vs s3:",round(cosine_similarity(v2, v3), 2))