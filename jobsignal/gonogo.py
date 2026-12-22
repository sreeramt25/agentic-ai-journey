from dotenv import load_dotenv
from langchain_core.documents import Document
import pandas as pd
from db import engine
from sqlalchemy import text
from pathlib import Path
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()
scam_100 = """ select * 
    from jobs_library 
    where verdict = 'scam' and source = 'emscad' 
    order by id asc
    Limit 100"""

legit_100 = """ select * 
    from jobs_library 
    where verdict = 'legit' and source = 'emscad' 
    order by id asc
    Limit 100"""

df_scam = pd.read_sql(text(scam_100),engine)
df_legit = pd.read_sql(text(legit_100),engine)
engine.dispose()  
library_df = pd.concat([df_scam,df_legit],ignore_index= True)

docs= []
ids = []
for row in library_df.itertuples(index= False):
    docs.append(Document(page_content = row.message ,metadata = {"id" : row.id,
                "source" : row.source, "verdict" : row.verdict,"scam_type" : row.scam_type, "channel" : row.channel}))
    ids.append(row.id)

folder = Path(__file__).parent
chroma_path = folder/"chroma_db"

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store = Chroma(
    collection_name= "gonogo",
    embedding_function= embeddings,
    persist_directory= chroma_path )

vector_store.add_documents(docs, ids =ids)

stored = vector_store.get()
print(len(stored["ids"]))