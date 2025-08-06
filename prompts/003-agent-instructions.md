# Prompt: Aviation Knowledge Graph Agent Instructions and System Design
**Date:** 2025-08-06
**Prompt:**
User requested a system design for an aviation ground school training platform, including:
- Knowledge graph for course material to gain PPL in USA
- Web and mobile app architecture
- Updatable course material with change tracking
- Student progress tracking
- Use of Firebase or managed DB
- LLM-based learning UX adaptation
- Module for building initial course materials from FAA/public sources
- Initial parser design for manual upload and parsing from local files, GCS, Firebase Storage, Drive
- Knowledge graph construction workflow
- Python script for parsing PDF course materials
- Request to save agent instructions to prompts

**Generated Code/Changes:**
- System architecture and workflow outlined for web/mobile, backend, and database
- LLM-inspired UX features suggested (chatbot, adaptive quizzes, personalized paths)
- Course material builder module plan for importing and mapping FAA/public content
- Initial parser module design documented in `parser/readme.md`
- Code scaffolding for parser handlers, triggers, and graph extraction in `parser/README-code-scaffolding.md`
- Python script `parser/pdf_parser.py` for extracting text from PDF course materials
- All agent-driven instructions and design steps summarized here for future reference
