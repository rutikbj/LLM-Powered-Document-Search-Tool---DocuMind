# llm/llm_answer.py

import os
from typing import List, Dict
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

# Azure OpenAI Client
client = AzureOpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    api_version=os.getenv("LLM_OPEN_API_VERSION"),
    azure_endpoint=os.getenv("LLM_BASE_URL"),
)

DEPLOYMENT_NAME = os.getenv("LLM_MODEL_NAME")


def generate_summary_from_chunks(top_chunks: List[Dict]) -> str:
    """
    Generates a summary based on top retrieved chunks using Azure OpenAI.
    """

    context = "\n\n".join([chunk["chunk_text"] for chunk in top_chunks])

    prompt = f"""You are a knowledgeable assistant helping a user understand document content. 
Use the provided document context to generate a clear, accurate, and concise answer. 

Your answer must:
- Be based ONLY on the document context.
- Avoid hallucinating or external knowledge.
- Include definitions or summaries if helpful.

Chunks:
{context}

Summary:"""

    try:
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful data summarization assistant.",
                },
                {"role": "user", "content": prompt},
            ],
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"⚠️ Azure OpenAI Error: {e}"
