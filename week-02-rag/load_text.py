

with open ("week-02-rag/docs/sql_notes.txt", 'r', encoding='utf-8') as f:
    data = f.read()

print(type(data))
print(len(data))
print(data[:100])