import requests
from urllib.parse import quote


def get_cat_image(text: str) -> bytes:
    url = f"https://cataas.com/cat/says/{quote(text)}"
    response = requests.get(url)
    response.raise_for_status()
    return response.content