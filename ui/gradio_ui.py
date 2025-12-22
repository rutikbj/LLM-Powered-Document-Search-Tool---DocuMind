import gradio as gr
from loaders.file_loader import load_documents
from splitters.text_splitter import split_documents
from embeddings.embedder import generate_embeddings
from vector_store.vector_store import search_similar_chunks
from llm.llm_answer import generate_summary_from_chunks


def process_query(files, query):
    try:
        if not files or not query:
            return "Please upload one or more documents and enter a query.", "", ""

        # Step 1: Load and combine all documents
        docs = []
        for file in files:
            docs.extend(load_documents(file))

        # Step 2: Split into chunks
        chunks = split_documents(docs, max_tokens=300)

        # Step 3: Generate embeddings
        embedded_chunks = generate_embeddings(chunks)

        # Step 4: Semantic Search
        top_chunks = search_similar_chunks(query, embedded_chunks, top_k=3)

        # Format chunk display
        chunk_texts = ""
        for result in top_chunks:
            chunk_texts += f"{result['filename']} - Chunk {result['chunk_id']} (Score: {result['score']:.4f})\n"
            chunk_texts += result["chunk_text"][:400] + "\n---\n"

        # Step 5: Generate summary of chunks using Gemini
        summary = generate_summary_from_chunks(top_chunks)

        return "", chunk_texts.strip(), summary

    except Exception as e:
        error_message = f" Error: {str(e)}"
        return error_message, error_message, error_message


def gradio_ui():
    with gr.Blocks(title="LLM-Powered Document Search Tool") as demo:
        gr.Markdown("# 🔍 LLM-Powered Document Search Tool - DocuMind ")

        with gr.Row():
            file_input = gr.File(
                label="Upload Documents",
                file_types=[".pdf", ".txt", ".docx"],
                file_count="multiple",
            )

        query_input = gr.Textbox(
            label=" Enter your query",
            placeholder="e.g. What are OOP concepts?",
            lines=4,  # Increased height
            max_lines=6,
        )

        with gr.Row():
            search_button = gr.Button("🔎 Search")

        error_output = gr.Textbox(label=" Message", interactive=False)
        chunk_output = gr.Textbox(
            label=" Top 3 Relevant Chunks", lines=8, interactive=False
        )
        llm_output = gr.Textbox(label=" Summary", lines=6, interactive=False)

        search_button.click(
            fn=process_query,
            inputs=[file_input, query_input],
            outputs=[error_output, chunk_output, llm_output],
        )

    return demo
