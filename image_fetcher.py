from duckduckgo_search import DDGS


def get_food_image(food_name):

    with DDGS() as ddgs:

        results = list(
            ddgs.images(
                keywords=food_name + " food",
                max_results=1
            )
        )

        if results:
            return results[0]["image"]

    return None
