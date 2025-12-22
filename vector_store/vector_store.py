# vector_store/vector_store.py

from typing import List, Dict
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load the same SentenceTransformer model used during embedding
# This ensures query and document chunks are in the same vector space
model = SentenceTransformer("all-MiniLM-L6-v2")


def search_similar_chunks(query: str, embedded_chunks: List[Dict], top_k: int = 10) -> List[Dict]:
    """
    Performs semantic search to find the most relevant chunks for a given query.
    
    Parameters:
    - query (str): The user's natural language search input.
    - embedded_chunks (List[Dict]): List of chunk dictionaries that already contain embeddings.
    - top_k (int): Number of top similar chunks to return (default is 3).
    
    Returns:
    - List[Dict]: Top-k chunks with an added 'score' field showing similarity.
    """

    # Step 1: Convert the user query into an embedding (vector representation)
    query_embedding = model.encode([query])[0]  # Shape: (384,) vector

    # Step 2: Extract all stored chunk embeddings into a NumPy array
    chunk_embeddings = np.array([chunk['embedding'] for chunk in embedded_chunks])

    # Step 3: Compute cosine similarity between the query and all chunk embeddings
    similarities = cosine_similarity([query_embedding], chunk_embeddings)[0]  # Shape: (n_chunks,)

    # Step 4: Get the indices of the top_k most similar chunks (highest similarity first)
    sorted_indices = similarities.argsort()[::-1][:top_k]

    # Step 5: Collect the top_k results with their similarity scores
    results = []
    for idx in sorted_indices:
        result = embedded_chunks[idx].copy()  # Make a copy of the chunk
        result["score"] = round(float(similarities[idx]), 4)  # Add similarity score
        results.append(result)

    return results
