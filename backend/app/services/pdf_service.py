import pymupdf
import re


def extract_text_from_pdf(filepath):

    with pymupdf.open(filepath) as document:

        extracted_pages = []

        for page_number, page in enumerate(document):

            text = page.get_text()
            text = clean_text(text)

            extracted_pages.append({
                "page": page_number + 1,
                "text": text
            })

    return extracted_pages


def clean_text(text):

    text = re.sub(r'\s+', ' ', text)

    return text.strip()