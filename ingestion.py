from sentence_transformers import SentenceTransformer
import psycopg
from pgvector.psycopg import register_vector

from pdf_reader import extract_text
from chunking import chunk_text

# PDF yolu
pdf_path = "documents/AGU_Bilgisayar_Staj_Yonergesi (1).pdf"

# PDF'den metni çıkar
text = extract_text(pdf_path)

# Chunk'lara böl
chunks = chunk_text(text)

# Embedding modeli
model = SentenceTransformer("all-MiniLM-L6-v2")

# PostgreSQL bağlantısı
conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="local_rag",
    user="postgres",
    password="1234"
)

register_vector(conn)

cursor = conn.cursor()

# Her chunk için embedding üret ve kaydet
for chunk in chunks:
    embedding = model.encode(chunk)

    cursor.execute(
        """
        INSERT INTO documents (content, embedding)
        VALUES (%s, %s)
        """,
        (chunk, embedding)
    )

conn.commit()

print(f"✅ {len(chunks)} adet chunk başarıyla kaydedildi.")

cursor.close()
conn.close()