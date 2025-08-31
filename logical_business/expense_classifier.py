# Expenses considered essential for daily living in Guatemala
ESSENTIAL_EXPENSES = [
    # Housing
    "rent", "alquiler", "mortgage", "debt", "loan",

    # Utilities
    "electricity", "water", "gasoline", "internet", "phone", "insurance",

    # Education
    "school fees", "education", "books", "tuition", "courses", "training",

    # Food and groceries
    "groceries", "market", "supermarket", "basic food"
]


# Expenses considered microexpenses (optional / avoidable) in Guatemala
MICRO_EXPENSES = [
    # Streaming services
    "netflix", "disney+", "prime video", "hbo", "crunchyroll", "spotify",

    # Food & drinks
    "coffee", "snacks", "junk food",
    "fast food", "pizza", "hamburgers",

    # Delivery apps
    "ubereats", "glovo", "hugoapp", "pedidos ya",

    # Leisure
    "gaming skins", "apps", "toys", "concerts", "luxury items",
    "impulse shopping", "cinema", "movies", "theme parks"
]


def classify_expense(name: str, amount: float) -> str:
    """
    Classifies an expense as 'essential' or 'microexpense' based on keywords.
    If no match is found, returns 'needs_confirmation' so the GUI can ask the user.

    Fallback suggestion (not final decision):
        - If amount > 2000 => suggest 'essential'
        - If amount <= 2000 => suggest 'microexpense'
    """
    lower_name = name.lower()

    if lower_name in ESSENTIAL_EXPENSES:
        return "essential"

    if lower_name in MICRO_EXPENSES:
        return "microexpense"

    return "needs_confirmation"

