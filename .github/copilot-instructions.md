# GitHub Copilot Instructions

When generating or refactoring code for this project, adhere to the following strict rules:

## 1. Architectural Integrity
- **UI Logic ONLY**: Files inside `src/ui/` must only contain `streamlit` commands. DO NOT write file I/O operations (e.g., `open(file, 'wb')`) or database queries inside UI files.
- **Service Isolation**: If generating a new feature, place the business logic in `src/services/` and import it into the Streamlit UI.
- **Config as Source of Truth**: NEVER use `os.environ.get()` outside of `src/config/settings.py`. If you need an environment variable, import the settings module.

## 2. LLM & Vector DB Implementation
- Use `models/gemini-3.1-pro` for text generation and `models/gemini-embedding-2-preview` for embeddings, loaded via the configuration layer, not hardcoded strings.
- Only call `genai.configure()` ONCE during application initialization, preferably in `src/lib/llm.py`. Do not re-configure the API inside generation functions.

## 3. Style & Python Standards
- Use Type Hints (PEP 484) for all function arguments and return types.
- Ensure all custom imports use absolute paths starting with `src.` (e.g., `from src.utils.text_utils import normalize_text`).