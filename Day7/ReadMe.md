# Day 7 — Human-in-the-Loop Order Approval

A LangGraph workflow for **Senpai's Shelf** that extracts structured figurine orders, pauses for owner approval (`Super Senpai`) using `interrupt()` / `Command(resume=...)`, and saves approved orders to `data/orders.csv`.

## Run Locally

1. Ensure `GROQ_API_KEY` is set in `.env` at the repository root.
2. Run:
   ```bash
   python Day7/app.py
   ```
   Example input: `I'm Kris, book 2 Gojo Satoru Nendoroids for 24 Dec`
