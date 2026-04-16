# 📚 RESEARCH RAG CORE - Phase 0 MVP

## 📝 Mục đích (Purpose)
Dự án hỗ trợ các nhà nghiên cứu tự động hóa quá trình đọc và tổng hợp tài liệu học thuật. Người dùng có thể trò chuyện trực tiếp với kho tài liệu của mình để khai thác thông tin nhanh chóng và chính xác.

## 💡 Ý tưởng (Core Idea)
Sử dụng mô hình ngôn ngữ lớn (Gemini 3.1 Pro) kết hợp kỹ thuật **Retrieval-Augmented Generation (RAG)** để đảm bảo câu trả lời bám sát dữ liệu gốc, tự động gắn trích dẫn (citations) vào nội dung đầu ra.

## 🚀 Use Case (Phase 0)
1. **Tổng hợp nhanh:** Tóm tắt các đóng góp chính của bài báo.
2. **So sánh tài liệu:** Phân tích điểm khác biệt giữa các phương pháp.
3. **Trích xuất thông số kỹ thuật:** Tìm kiếm thông số, thuật toán, công thức toán học.
4. **Hỗ trợ viết học thuật:** Tạo bản thảo mục "Related Work" kèm trích dẫn gốc.

## 🏗️ Cấu trúc dự án
Dự án áp dụng Layered Architecture, tối ưu hóa cho bảo trì và tích hợp AI (Copilot):
- `src/ui/`: Giao diện người dùng Streamlit (chỉ chứa logic hiển thị).
- `src/services/`: Chứa core business logic (RAG orchestration, Document processing).
- `src/lib/`: Wrappers quản lý API bên thứ ba (ChromaDB, Gemini).
- `src/config/`: Quản lý các biến môi trường và settings chung.

## Cấu trúc thư mục

```
research-rag-core/
├── data/                      # Local data (Ignored by Git)
│   ├── pdfs/
│   └── chroma_db/
├── src/                       # Application Source Code
│   ├── config/
│   │   └── settings.py        # Centralized .env loading
│   ├── lib/                   # External wrappers
│   │   ├── llm.py             # Gemini API client initialization
│   │   └── vector_db.py       # ChromaDB client and embedding setup
│   ├── services/              # Business Logic
│   │   ├── document_service.py # Ingestion flow (File -> Chunk -> DB)
│   │   └── rag_service.py     # Retrieval and generation flow
│   ├── ui/                    # Streamlit UI
│   │   ├── components/        # Reusable UI widgets (e.g., sidebar)
│   │   ├── pages/             # Individual Streamlit pages
│   │   │   ├── 1_chat.py
│   │   │   └── 2_admin.py
│   │   └── app.py             # Main entry point (Streamlit native routing)
│   └── utils/                 # Pure helper functions
│       └── text_utils.py      # Hashing, normalization
├── .env
├── requirements.txt
└── README.md
```

## 🛠️ Yêu cầu & Cài đặt
1. Cài đặt Python 3.9+
2. `pip install -r requirements.txt`
3. Cấu hình `.env` với `GEMINI_API_KEY`.
4. Chạy app: `streamlit run src/ui/app.py`