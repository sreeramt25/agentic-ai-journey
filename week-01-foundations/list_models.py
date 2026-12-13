from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

for model in client.models.list():
    if "mini" in model.id or "nano" in model.id or "luna" in model.id:
        print(model.id)