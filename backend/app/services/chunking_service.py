from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_text(extracted_pages):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = []

    for page in extracted_pages:

        page_chunks = text_splitter.split_text(page["text"])

        for chunk in page_chunks:

            chunks.append({
                "page": page["page"],
                "text": chunk
            })

    return chunks