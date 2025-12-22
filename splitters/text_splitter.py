# splitters/text_splitter.py

from typing import List

def split_into_chunks(text: str, max_tokens: int = 500) -> List[str]:
    """
    Splits a long string of text into smaller chunks based on word count.
    
    Parameters:
    - text (str): The full text to split.
    - max_tokens (int): Approximate number of words per chunk.
    
    Returns:
    - List of text chunks (List[str]).
    """
    words = text.split()  # Split text into individual words
    chunks = []

    # Loop through words and create chunks of max_tokens size
    for i in range(0, len(words), max_tokens):
        chunk = " ".join(words[i:i + max_tokens])
        chunks.append(chunk)

    return chunks


def split_documents(docs: List[dict], max_tokens: int = 500) -> List[dict]:
    """
    Splits content of each document into smaller chunks for further processing 
    (e.g., embedding, search).
    
    Parameters:
    - docs (List[dict]): List of documents. Each document should have 'filename' and 'content'.
    - max_tokens (int): Max words allowed in one chunk.
    
    Returns:
    - List of chunk dictionaries. Each chunk has filename, chunk_id, and chunk_text.
    """
    all_chunks = []

    # Process each document
    for doc in docs:
        text_chunks = split_into_chunks(doc["content"], max_tokens=max_tokens)

        # Tag each chunk with its index and source filename
        for i, chunk in enumerate(text_chunks):
            all_chunks.append({
                "filename": doc["filename"],
                "chunk_id": i,
                "chunk_text": chunk
            })

    return all_chunks
