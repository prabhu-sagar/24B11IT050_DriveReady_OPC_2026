import csv
from pathlib import Path
import chromadb
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool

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

HOURS = {
    "monday": "10 am to 9 pm",
    "tuesday": "10 am to 9 pm",
    "wednesday": "10 am to 9 pm",
    "thursday": "10 am to 9 pm",
    "friday": "10 am to 9 pm",
    "saturday": "10 am to 10 pm",
    "sunday": "11 am to 7 pm",
}

FAQS = {
    "delivery": "We deliver across India via tracked courier. Shipping is Rs 100, free for orders above Rs 2,500.",
    "payment": "We accept UPI, cards, and cash at the store. Orders above Rs 5,000 need a 50% advance by UPI.",
    "cancellation": "Cancellation is free up to 24 hours before dispatch or pickup. After that, the advance is not refunded.",
    "preorders": "Limited-edition Japan pre-orders take 3 to 4 weeks to arrive and require a 50% advance.",
    "authenticity": "All figurines are 100% authentic Japanese imports with official hologram stickers and sealed boxes.",
    "packaging": "Every figure is bubble-wrapped and shipped in double-walled boxes to prevent box dents.",
    "returns": "Damaged or defective items can be exchanged within 48 hours of delivery with an unboxing video.",
    "storage": "Keep figures away from direct sunlight and high heat to prevent paint fading or warping.",
    "gift_wrap": "Anime-themed gift wrapping and a custom note are free on request.",
    "keychains": "Complimentary anime sticker pack included with every figurine order.",
    "discounts": "We do not accept haggling. Bulk-order discounts need the Super Senpai's (store owner) approval.",
    "pickup": "Store pickup is available during opening hours: Monday to Friday 10 am to 9 pm, Saturday 10 am to 10 pm, Sunday 11 am to 7 pm.",
}

chroma_dir = BASE_DIR / "data" / "chroma"
chroma_dir.mkdir(parents=True, exist_ok=True)
client = chromadb.PersistentClient(path=str(chroma_dir))
faq = client.get_or_create_collection(name="senpais_shelf_faq")
faq.upsert(ids=list(FAQS.keys()), documents=list(FAQS.values()))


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


@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a quantity of one inventory item.

    Args:
        item: Figurine or keychain name, e.g. "gojo satoru nendoroid" or "luffy gear 5 scale figure"
        qty: How many the customer wants
    """
    price = INVENTORY.get(item.lower().strip())
    if price is None:
        return f"'{item}' is not in our catalog. Let me check with the Super Senpai (store owner)!"
    return f"{qty} x {item} = Rs {price * qty}"


@tool
def is_open(day: str) -> str:
    """Check Senpai's Shelf store hours for a day of the week, e.g. "sunday"."""
    hours = HOURS.get(day.lower().strip())
    return f"Open {hours} on {day}." if hours else f"'{day}' is not a day of the week."


@tool
def search_faq(question: str) -> str:
    """Search Senpai's Shelf policies and FAQs: delivery, payment, cancellation,
    pre-orders, authenticity, packaging, returns, storage, gift wrap and discounts.
    Use for any question about rules or policies, not for prices or opening hours."""
    results = faq.query(query_texts=[question], n_results=3)
    return "\n".join(results["documents"][0])
