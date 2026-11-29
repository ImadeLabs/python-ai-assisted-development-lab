"""Reusable Python functions for the AI-Assisted Development Lab."""


def normalize_name(name: str) -> str:
    """Trim whitespace and normalize a person's name."""
    return " ".join(name.strip().split())


def calculate_discount(price: float, discount_percent: float) -> float:
    """Return a discounted price; reject invalid inputs."""
    if price < 0:
        raise ValueError("price must not be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return round(price * (1 - discount_percent / 100), 2)


def summarize_sales(sales: list[float]) -> dict[str, float | int]:
    """Summarize a list of sales values."""
    if any(value < 0 for value in sales):
        raise ValueError("sales values must not be negative")
    return {
        "count": len(sales),
        "total": round(sum(sales), 2),
        "average": round(sum(sales) / len(sales), 2) if sales else 0.0,
        "maximum": round(max(sales), 2) if sales else 0.0,
    }


def word_count(text: str) -> int:
    """Count whitespace-separated words."""
    return len(text.split())
