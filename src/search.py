from ddgs import DDGS


def get_live_cricket_news():
    """
    Fetch latest cricket news from DuckDuckGo.
    Returns a single string containing top search results.
    """

    query = "Cricket latest news tournament winners ICC recent matches"

    news = []

    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=5)

            for result in results:
                title = result.get("title", "")
                body = result.get("body", "")
                news.append(f"{title}\n{body}")

    except Exception as e:
        return f"Error while searching: {e}"

    return "\n\n".join(news)