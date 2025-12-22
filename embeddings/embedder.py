# embeddings/embedder.py

from typing import List, Dict
from sentence_transformers import SentenceTransformer
from tqdm import tqdm  # Shows a progress bar for long operations

# Load the SBERT model globally once (efficient)
# This model converts text into high-dimensional vectors (embeddings)
model = SentenceTransformer("all-MiniLM-L6-v2")  # You can replace with other SentenceTransformer models


def generate_embeddings(chunks: List[Dict]) -> List[Dict]:
    """
    Takes a list of text chunks and generates vector embeddings using SentenceTransformer.
    
    Parameters:
    - chunks (List[Dict]): List of dictionaries with at least 'chunk_text' field.
    
    Returns:
    - Same list of chunks with a new 'embedding' key added (List[Dict]).
    """
    # Extract just the text from each chunk to embed
    texts = [chunk['chunk_text'] for chunk in chunks]
    
    print("🔍 Generating embeddings for text chunks...")

    # Use the preloaded model to encode all text chunks
    embeddings = model.encode(texts, show_progress_bar=True)

    # Add the embedding vector back to the corresponding chunk dictionary
    for i, chunk in enumerate(chunks):
        chunk['embedding'] = embeddings[i].tolist()  # Convert NumPy array to list for easier handling

    return chunks
