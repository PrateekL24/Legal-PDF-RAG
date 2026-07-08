import requests

from src.config.settings import settings
from src.query_expander import expand_query
from src.retriever import retrieve

API_KEY = settings.OPENROUTER_API_KEY


print("Loading Legal AI Assistant...")


while True:

    query = input("\nAsk Question (exit to quit): ")

    if query.lower() == "exit":
        break

    # ---------------------------
    # Expand Query
    # ---------------------------
    expanded_query = expand_query(query)

    print(f"\nExpanded Query : {expanded_query}")

    # ---------------------------
    # Retrieve Documents
    # ---------------------------
    results = retrieve(query)

    # ---------------------------
    # Build Context
    # ---------------------------
    context = ""

    for rerank_score, result in results[:5]:

        context += (
            f"Rerank Score : {rerank_score:.4f}\n"
            f"Document : {result.payload['document']}\n"
            f"Section : {result.payload['section']}\n"
            f"Page : {result.payload['page']}\n"
            f"Chunk ID : {result.payload['chunk_id']}\n\n"
            f"{result.payload['text']}\n"
            f"\n{'=' * 80}\n\n"
        )

    # ---------------------------
    # Prompt
    # ---------------------------
    prompt = f"""
You are an expert Legal AI Assistant.

Use ONLY the supplied context.

Rules:

- Never use outside knowledge.
- If the answer is not found, say:
  "I could not find the answer in the supplied document."
- Combine information from multiple chunks.
- Mention page numbers.
- Mention section names.
- Don't hallucinate.

Context:

{context}

Question:

{query}

Return exactly in this format:

## Answer

...

## Key Points

- ...

## Sources

- Page ...
- Section ...
"""

    # ---------------------------
    # Call OpenRouter
    # ---------------------------
    try:

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": settings.OPENROUTER_MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            },
            timeout=60
        )

        print("\nStatus Code:", response.status_code)

        data = response.json()

        if response.status_code != 200:
            print(data)
            continue

        print("\nAnswer:\n")
        print(data["choices"][0]["message"]["content"])

    except requests.exceptions.RequestException as e:
        print(f"\nOpenRouter Error: {e}")
        continue