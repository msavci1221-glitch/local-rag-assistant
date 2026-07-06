import psycopg

try:
    conn = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="local_rag",
        user="postgres",
        password="1234"
    )

    print("✅ PostgreSQL bağlantısı başarılı!")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM documents;
    """)

    rows = cursor.fetchall()

    print(rows)

    cursor.close()
    conn.close()

except Exception as e:
    print("❌ Hata:")
    print(e)