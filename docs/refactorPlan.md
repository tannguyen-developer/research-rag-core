# Refactor Plan

## File-Level Refactor Plan

Old Structure | New Structure | Action Required
--- | --- | ---
app.py | src/ui/app.py | Move & Split. Refactor to use native st.Page routing. Move file saving logic out of UI.
Part of app.py | src/ui/pages/1_chat.py | Extract. Move chat interface here.
Part of app.py | src/ui/pages/2_admin.py | Extract. Move collection management here.
core/ingestion.py | src/services/document_service.py | Rename & Refactor. Remove direct ChromaDB calls. Delegate to vector_db.py.
Part of ingestion.py | src/utils/text_utils.py | "Extract. Move normalize_text, validate_text, hash_text here."
core/rag_engine.py | src/services/rag_service.py | Rename & Refactor. Remove genai.configure from function body. Read models from config.
core/vector_store.py | src/lib/vector_db.py | Rename. Ensure models use config/settings.py instead of hardcoded strings.
None | src/config/settings.py | Create. Single source of truth for os.environ and .env parsing.

## Enforce Architectural Rules

- Dependency Flow: UI (src/ui) -> Services (src/services) -> Lib/Utils (src/lib, src/utils). Inner layers must never import from outer layers.

- Configuration: No os.environ.get() scattered across files. All environment variables must be loaded and typed inside src/config/settings.py.

- UI Logic boundaries: Streamlit files (src/ui) are strictly for rendering. They handle st.write, st.button, etc. Any data manipulation, file saving, or API calling is passed to a function in src/services.

- API Client Instantiation: Clients (like Gemini genai) must be configured exactly once at the application startup or module load level, never inside execution loops or request handlers.

- Naming Conventions: Files use snake_case. Classes use PascalCase. Services are suffixed with _service.py (e.g., rag_service.py).

## Risk & Impact Assessment & Strategy

### Identified Risks:

- Database Corruption/Schema Mismatch: If you change the EMBED_MODEL in .env and start using it properly, the existing data/chroma_db will crash because the dimension size of the new embeddings will clash with the old ones.

- Relative Pathing Errors: Moving from core/ to src/ will break file path resolution for the data/pdfs and data/chroma_db folders if they were relying on __file__ relative paths.

### Step-by-Step Refactor Strategy:

- Step 1: Scaffolding. Create the new src/ folder tree and move the configuration files (README.md, .env, requirements.txt) to the root. Set up src/config/settings.py first to parse the .env.

- Step 2: Migrate Infrastructure (src/lib). Move the VectorDB logic and isolate the Gemini API initialization. Crucial: Ensure the paths pointing to data/chroma_db are absolute paths calculated from the project root in the new settings.py.

- Step 3: Migrate Services (src/services). Refactor the RAG logic and Ingestion logic. Remove the hardcoded genai.configure() calls. Implement type hints and dependency injection (pass the db client into the service).

- Step 4: Wipe Legacy Database. Because the code is moving from hardcoded models to configurable ones, manually delete the data/chroma_db folder to ensure a clean start with the new embedding configurations.

- Step 5: Rebuild UI (src/ui). Build app.py using standard st.Page routing. Move the chat and admin code into the respective pages/ files. Remove all data-saving logic from the UI layer and route the uploaded st.file_uploader buffer directly to the document service.

- Step 6: Cleanup. Delete the old core/ folder and legacy app.py. Test document ingestion and RAG querying.