import csv
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

BASE_DIR = Path(__file__).resolve().parent
load_dotenv()
load_dotenv(BASE_DIR.parent / ".env")

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.3, max_retries=3)

INVENTORY = {
    "gojo satoru nendoroid": 4500,
    "luffy gear 5 scale figure": 12000,
    "naruto ramen pop": 1500,
    "anya forger chibi": 2200,
    "zoro katana keychain": 450,
}


def save_order(order: dict, path: str | Path | None = None) -> None:
    """Append one approved order to the orders file."""
    target = Path(path) if path else BASE_DIR / "data" / "orders.csv"
    target.parent.mkdir(parents=True, exist_ok=True)
    is_new = not target.exists()
    with open(target, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "item", "qty", "date", "hologram_verified", "total"],
        )
        if is_new:
            writer.writeheader()
        writer.writerow(order)
