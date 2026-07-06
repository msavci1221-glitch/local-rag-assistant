from sentence_transformers import SentenceTransformer

print("Model yükleniyor...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model hazır!")

text = "Python çok güçlü bir programlama dilidir."

embedding = model.encode(text)

print(f"Embedding boyutu: {len(embedding)}")

print("İlk 10 değer:")
print(embedding[:10])