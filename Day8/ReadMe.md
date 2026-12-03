# Day 8 — Multi-Agent Store Team (Supervisor Pattern)

A multi-agent LangGraph team for **Senpai's Shelf** coordinated by a supervisor node:
- **Sales & Support (`agent.py`):** Answers catalog, hours, and policy questions using `get_price`, `is_open`, and persistent ChromaDB `search_faq`, and extracts complete orders.
- **Marketing (`agent.py`):** Drafts promotional Instagram posts for `Owner:` / `Super Senpai:` prompts.
- **Owner Approval + Operations (`agent.py`):** Pauses for Super Senpai approval via `interrupt()` / `Command(resume=...)` and saves approved orders to `data/orders.csv` with an invoice.

## Run Locally

1. Ensure `GROQ_API_KEY` is set in `.env` at the repository root.
2. Run:
   ```bash
   python Day8/app.py
   ```
   Example inputs:
   - `Do you ship figurines across India?`
   - `I'm Kris, book 2 Gojo Satoru Nendoroids for 24 Dec`
   - `Owner: write an Instagram post about our Gojo Nendoroids`
