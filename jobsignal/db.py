import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

load_dotenv()
url = URL.create(
    "postgresql+psycopg",
    username=os.getenv("PG_USER"),
    password=os.getenv("PG_PASSWORD"),
    host=os.getenv("PG_HOST"),
    port=int(os.getenv("PG_PORT")),
    database=os.getenv("PG_DB"),
)

engine = create_engine(url)

if __name__ == '__main__':
    with engine.connect() as conn:
        row = conn.execute(text("SELECT current_database(), current_user")).fetchone()
    print(f"db={row[0]} user={row[1]}")