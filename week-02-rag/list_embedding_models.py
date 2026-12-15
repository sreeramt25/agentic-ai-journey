from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

response = client.embeddings.create(
    model="text-embedding-3-small",
    input="I love artificial intelligence.",
)
data = response.data[0].embedding
print(len(data))
print(data[:5])
print(type(data))