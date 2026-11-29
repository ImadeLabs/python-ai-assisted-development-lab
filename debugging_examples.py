"""Small debugging demonstrations with common mistakes and fixes."""


def safe_average(numbers: list[float]) -> float:
    """Compute an average while handling empty input."""
    if not numbers:
        raise ValueError("Cannot calculate an average of an empty list")
    return sum(numbers) / len(numbers)


def find_user(users: list[dict], user_id: int) -> dict | None:
    """Return the user matching an ID, or None if not found."""
    for user in users:
        if user.get("id") == user_id:
            return user
    return None


if __name__ == "__main__":
    sample_users = [
        {"id": 1, "name": "Ada"},
        {"id": 2, "name": "Grace"},
    ]
    print("Average:", safe_average([10, 20, 30]))
    print("Found:", find_user(sample_users, 2))
    # Try safe_average([]) to see a deliberate ValueError and inspect its traceback.
