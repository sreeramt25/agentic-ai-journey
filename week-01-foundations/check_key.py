from dotenv import load_dotenv
import os

def get_api_key():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key == "" or api_key is None:
        raise ValueError("OPENAI_API_KEY not found")
    return api_key
try:
    key = get_api_key()
    print(key[:7])
    print(len(key))
except ValueError as e:
    print("error",e)
    