# core/rag_engine.py
import os
import google.generativeai as genai

from core.vector_store import similarity_search

def get_answer(query):
    # =========================
    # 1. RETRIEVAL (VECTOR)
    # =========================
    results = similarity_search(query, k=5)

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    if not documents:
        return "Không tìm thấy thông tin phù hợp.", []

    # =========================
    # 2. BUILD CONTEXT
    # =========================
    context = ""
    sources = set()

    for doc, meta in zip(documents, metadatas):
        source = meta.get("source", "Unknown")
        page = meta.get("page", 0) + 1

        sources.add(f"{source} (Trang {page})")

        context += f"[{source} - Trang {page}]\n{doc}\n\n"

    # =========================
    # 3. GENERATION
    # =========================
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])

    model = genai.GenerativeModel("models/gemini-3.1-pro")

    prompt = f"""
Bạn là trợ lý nghiên cứu.

Chỉ dùng context dưới đây để trả lời.

Context:
{context}

Câu hỏi: {query}

Yêu cầu:
- Trả lời tiếng Việt
- Không hallucinate
- Nếu thiếu thông tin → nói rõ
- Có citation [Nguồn - Trang]
"""

    response = model.generate_content(
        prompt,
        generation_config={"temperature": 0.1}
    )

    return response.text, list(sources)