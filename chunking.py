def chunk_text(text, chunk_size=500):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


if __name__ == "__main__":

    print("Program başladı")

    text = """
    Buraya PDF'den çıkan metin gelecek.
    """

    chunks = chunk_text(text)

    print(f"Toplam Chunk: {len(chunks)}")

    for i, chunk in enumerate(chunks, start=1):
        print(f"\n------ Chunk {i} ------\n")
        print(chunk)

    print("Program bitti")