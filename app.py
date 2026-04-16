# app/main.py
import streamlit as st
import os
from dotenv import load_dotenv

from core.ingestion import process_pdf
from core.rag_engine import get_answer

from core.vector_store import (
    list_collections,
    get_collection_records,
    delete_record
)

load_dotenv()

st.set_page_config(page_title="Research RAG MVP", layout="wide")

# =========================
# ROUTING (query params)
# =========================
params = st.query_params
page = params.get("page", "chat")
collection = params.get("collection", None)

# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.header("Tài liệu nghiên cứu")

    uploaded_files = st.file_uploader(
        "Tải lên PDF", type="pdf", accept_multiple_files=True
    )

    if st.button("Xử lý tài liệu"):
        with st.spinner("Đang ingest..."):
            for file in uploaded_files:
                path = os.path.join("data/pdfs", file.name)
                with open(path, "wb") as f:
                    f.write(file.getbuffer())
                process_pdf(path)
            st.success("Done")

    st.divider()
    st.subheader("📦 Collections")

    collections = list_collections()

    for col in collections:
        st.markdown(
            f"[📁 {col}](?page=data&collection={col})",
            unsafe_allow_html=True
        )

    st.divider()
    st.markdown("[💬 Chat](?page=chat)", unsafe_allow_html=True)

# =========================
# PAGE: DATA ADMIN
# =========================
if page == "data" and collection:

    st.title(f"📦 Collection: {collection}")

    # --- controls ---
    col1, col2 = st.columns([2,1])

    with col1:
        search_query = st.text_input("🔍 Search keyword")

    with col2:
        page_num = st.number_input("Page", min_value=1, value=1)

    limit = 10
    offset = (page_num - 1) * limit

    # --- data fetch ---
    data = get_collection_records(offset=offset, limit=limit)

    ids = data.get("ids", [])
    docs = data.get("documents", [])
    metas = data.get("metadatas", [])

    st.markdown(f"**Records:** {len(ids)}")

    # --- render records ---
    for i in range(len(ids)):
        with st.container():
            st.markdown(f"### 🧾 {ids[i]}")

            st.text(docs[i][:500])

            with st.expander("Metadata"):
                st.json(metas[i])

            # delete button
            if st.button(f"❌ Delete {ids[i]}", key=ids[i]):
                delete_record(collection, ids[i])
                st.warning("Deleted. Reload page.")
            
            st.divider()

    st.stop()

# =========================
# PAGE: CHAT (default)
# =========================
st.title("📚 AI Research Assistant")

query = st.text_input("Ask something...")

if query:
    with st.spinner("Thinking..."):
        answer, sources = get_answer(query)

        st.markdown(f"### Answer\n{answer}")

        with st.expander("Sources"):
            st.write(sources)