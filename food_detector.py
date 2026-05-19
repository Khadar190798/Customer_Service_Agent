FOOD_ITEMS = [
    "pizza",
    "burger",
    "pasta",
    "steak",
    "salad",
    "fries",
    "ice cream",
    "cake",
    "sandwich",
    "waffles",
    "pancakes",
    "coffee"
]


def detect_foods(text):

    found = []

    text = text.lower()

    for food in FOOD_ITEMS:

        if food in text:
            found.append(food)

    return found