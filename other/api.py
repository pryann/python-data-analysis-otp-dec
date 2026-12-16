from json import load
from urllib.error import URLError
from urllib.request import urlopen


def fetch_from_url(url):
    try:
        with urlopen(url, timeout=10) as response:
            return load(response)
    except (URLError, TimeoutError) as err:
        print(f"API Error: {err}")
        return None


if __name__ == "__main__":
    result = fetch_from_url("https://jsonplaceholder.typicode.com/comments")
    print(type(result))
    print(result)
