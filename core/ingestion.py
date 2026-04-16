# core/ingestion.py
import os
import logging
import re
import hashlib
from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from core.vector_store import get_collection

# =========================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MIN_CHARS = 20

# =========================
# UTILS
# =========================
def normalize_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def validate_text(text: str) -> bool:
    return text and len(text.strip()) >= MIN_CHARS

def hash_text(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()

# =========================
# MAIN
# =========================
def process_pdf(pdf_path: str, batch_size: int = 100) -> bool:
    if not os.path.exists(pdf_path):
        logger.error(f"File không tồn tại: {pdf_path}")
        return False

    file_name = os.path.basename(pdf_path)

    try:
        logger.info(f"Đang đọc file: {file_name}")

        loader = PyPDFLoader(pdf_path)
        documents = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
        )

        chunks = splitter.split_documents(documents)

        processed: List[Document] = []

        for idx, chunk in enumerate(chunks):
            text = normalize_text(chunk.page_content)

            if not validate_text(text):
                continue

            chunk.page_content = text
            chunk.metadata.update({
                "source": file_name,
                "page": chunk.metadata.get("page"),
                "chunk_id": idx,
            })

            processed.append(chunk)

        if not processed:
            logger.warning("Không có nội dung hợp lệ")
            return False

        col = get_collection()

        # Lấy ID hiện có để tránh duplicate
        existing = set(col.get(limit=100000).get("ids", []))

        inserted = 0

        for i in range(0, len(processed), batch_size):
            batch = processed[i:i+batch_size]

            docs = []
            ids = []
            metas = []

            for doc in batch:
                text = doc.page_content
                doc_id = f"{file_name}_{hash_text(text)}"

                if doc_id in existing:
                    continue

                docs.append(text)
                ids.append(doc_id)
                metas.append(doc.metadata)

            if not docs:
                continue

            try:
                col.add(
                    documents=docs,
                    metadatas=metas,
                    ids=ids
                )
                inserted += len(docs)

            except Exception as e:
                logger.error(f"Batch failed: {e}", exc_info=True)

        logger.info(f"Done: {file_name} | inserted={inserted}")
        return True

    except Exception as e:
        logger.error(f"Lỗi xử lý: {e}", exc_info=True)
        return False