# Architecture Documentation

## Architecture Style
The project uses a **Layered Architecture** designed to isolate the user interface from external APIs and business logic. 

## Module Boundaries
* **UI Layer (`src/ui`)**: Handles strictly frontend concerns. Streamlit state and user inputs are managed here.
* **Service Layer (`src/services`)**: Acts as the orchestrator. For example, when querying about "Adaptive Mechanisms for Concept Drift", `rag_service.py` coordinates the prompt generation, vector retrieval, and LLM inference.
* **Infrastructure Layer (`src/lib`, `src/config`)**: Manages the persistent ChromaDB client, document embeddings, and the GenAI API connection.

## Data Flow
### 1. Ingestion Flow
1. User uploads PDF via `src/ui/pages/2_admin.py`.
2. UI passes binary data to `src/services/document_service.py`.
3. Service saves the file, parses it using LangChain, and splits text.
4. Service sends hashed chunks to `src/lib/vector_db.py`.
5. `vector_db.py` embeds and stores chunks in ChromaDB.

### 2. Retrieval & Generation Flow
1. User asks a research question via `src/ui/pages/1_chat.py`.
2. UI forwards query to `src/services/rag_service.py`.
3. Service requests nearest neighbors from `src/lib/vector_db.py`.
4. Service constructs the prompt with context and calls `src/lib/llm.py` (Gemini API).
5. Output and citations are returned to UI for rendering.