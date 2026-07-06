import fitz


def extract_text(pdf_path):
    doc = fitz.open(pdf_path)

    text = ""

    for page in doc:
        text += page.get_text()

    doc.close()

    return text


if __name__ == "__main__":

    pdf_path = "AGU_Bilgisayar_Staj_Yonergesi (1).pdf"

    text = extract_text(pdf_path)

    print(text)