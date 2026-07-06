from sentence_transformers import SentenceTransformer
from openai import OpenAI
import psycopg
from pgvector.psycopg import register_vector

# ==========================
# Embedding Modeli
# ==========================
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# ==========================
# Foundry Local Client
# ==========================
client = OpenAI(
    base_url="http://127.0.0.1:54957/v1",
    api_key="not-needed"
)


def search(question):
    """
    Kullanıcı sorusunu alır,
    Vector Search yapar,
    Phi-4 Mini ile cevap üretir.

    Geriye:
        answer
    döndürür.
    """

    # ==========================
    # Embedding
    # ==========================
    query_embedding = embedding_model.encode(question)

    # ==========================
    # PostgreSQL
    # ==========================
    conn = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="local_rag",
        user="postgres",
        password="1234"
    )

    register_vector(conn)

    cursor = conn.cursor()

    # ==========================
    # Semantic Search
    # ==========================
    cursor.execute(
        """
        SELECT
            content,
            embedding <=> %s AS distance
        FROM documents
        ORDER BY distance
        LIMIT 20;
        """,
        (query_embedding,)
    )

    results = cursor.fetchall()

    # ==========================
    # DEBUG: Bulunan chunkları göster
    # ==========================
    print("\n==============================")
    print("BULUNAN CHUNK'LAR")
    print("==============================")

    for i, (content, distance) in enumerate(results, start=1):
        print(f"\nChunk {i}")
        print(f"Distance : {distance:.4f}")
        print(content)
        print("-" * 80)

    # ==========================
    # Context
    # ==========================
    context = ""

    for content, distance in results:
        context += content
        context += "\n\n"

    # ==========================
    # Prompt
    # ==========================
    prompt = f"""
Sen bir Retrieval-Augmented Generation (RAG) asistanısın.

Aşağıdaki "Context", PDF dokümanından alınmış parçalardır.

Kurallar:

- Sorunun cevabı context içerisinde varsa mutlaka cevap ver.
- Başlık, bölüm adı, madde numarası ve tablolar da context'in bir parçasıdır.
- Birden fazla chunk birlikte anlam oluşturuyorsa hepsini değerlendir.
- Cevabı tahmin etme.
- Eğer cevap gerçekten context içerisinde yoksa sadece "Bilmiyorum." yaz.

------------------------
Context:

{context}

------------------------

Soru:
{question}

Cevap:
"""

    # ==========================
    # LLM
    # ==========================
    response = client.chat.completions.create(
        model="phi-4-mini-instruct-openvino-gpu:2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    cursor.close()
    conn.close()

    return answer


if __name__ == "__main__":

    while True:

        question = input("\nSoru (çıkmak için q): ")

        if question.lower() == "q":
            break

        answer = search(question)

        print("\n==========================")
        print("LLM CEVABI")
        print("==========================")
        print(answer)