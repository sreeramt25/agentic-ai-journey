from dotenv import load_dotenv
from langchain_core.documents import Document
import pandas as pd
from db import engine
from sqlalchemy import text
from pathlib import Path
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()
sql_library_full = """ select * 
    from jobs_library
    order by id asc """

library = pd.read_sql(text(sql_library_full),engine)
engine.dispose()

docs= []
ids = []
for row in library.itertuples(index= False):
    docs.append(Document(page_content = row.message ,metadata = {"id" : row.id,
                "source" : row.source, "verdict" : row.verdict,"scam_type" : row.scam_type, "channel" : row.channel,"archetype" : row.archetype}))
    ids.append(row.id)
print(len(docs))

folder = Path(__file__).parent
chroma_path = folder / "chroma_db"

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store = Chroma(
    collection_name= "jobsignal_library",
    embedding_function= embeddings,
    persist_directory= chroma_path )

if vector_store._collection.count() == 0:
    for i in range(0,len(docs),200):
        batch = docs[i:i+200]
        batch_ids = ids[i:i + 200]
        vector_store.add_documents(batch,ids = batch_ids)
        print(f"added {min(i + 200, len(docs))} / {len(docs)}")

else:
    print("already built, skipping")

print(f"Stored count: {len(vector_store.get(include=[])['ids'])}")