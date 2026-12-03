# One-Person-Company

Agentic AI workshop notebooks (Day 1 to Day 6) for **Senpai's Shelf**, a conversational anime figurine store assistant built with Groq, LangChain, LangGraph, and ChromaDB.

## Local Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure your Groq API key**
   Copy `.env.example` to `.env` and add your Groq API key:
   ```bash
   cp .env.example .env
   ```
   Then edit `.env`:
   ```env
   GROQ_API_KEY=your_actual_groq_api_key
   ```

3. **Run the notebooks**
   Open any notebook (`Day1`–`Day6`) in VS Code or Jupyter (`jupyter notebook` / `jupyter lab`) and run the cells in order.
   - **Day 3:** Uses `Day3/test.csv` for automated evaluation.
   - **Day 4–6 (Orders Sheet):** Works out of the box locally using an `orders.csv` fallback (or Google Sheets if you provide a `service_account.json` or run in Google Colab).
