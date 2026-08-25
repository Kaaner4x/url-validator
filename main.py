import sys
from urllib.parse import urlparse
import requests


def check_url_format(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme in ["http", "https"], result.netloc])
    except Exception:
        return False


def is_url_reachable(url: str) -> bool:
    try:
        response = requests.head(url, allow_redirects=True, timeout=5)
        return response.status_code < 400
    except requests.RequestException:
        return False


def main():
    user_input = (
        input("Please enter the URL you want to check: ").strip()
    )

    if not user_input:
        print("Invalid input. Please provide a URL.")
        return

    if not check_url_format(user_input):
        print(
            "❌ Invalid URL format! (e.g., must be https://www.example.com)"
        )
        return

    print("✔ URL format is valid. Checking server reachability...")

    if is_url_reachable(user_input):
        print("✅ URL is active and reachable!")
    else:
        print(
            "⚠️ URL format is valid, but the server is unreachable or returned an error."
        )


if __name__ == "__main__":
    main()