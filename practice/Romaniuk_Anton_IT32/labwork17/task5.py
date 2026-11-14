import json
import sys
import time
from pathlib import Path

import requests

NAME = "Anton Romaniuk"
GROUP = "IT-32"
URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
TIMEOUT = 10
MAX_AGE = 3600   # кеш дійсний 1 годину
BASE = Path(__file__).resolve().parent
CACHE = BASE / "cache" / "rates.json"


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def read_cache():
    """Повертає (rates, age_seconds) або None, якщо кешу немає / він пошкоджений / застарів."""
    if not CACHE.is_file():
        return None
    try:
        with CACHE.open(encoding="utf-8") as f:
            data = json.load(f)
        age = time.time() - float(data["fetched_at"])
        rates = data["rates"]
    except (json.JSONDecodeError, OSError, KeyError, TypeError, ValueError):
        print("cache is unreadable, it will be refreshed", file=sys.stderr)
        return None
    if not isinstance(rates, list) or age < 0 or age >= MAX_AGE:
        return None
    return rates, age


def fetch_rates():
    try:
        response = requests.get(URL, params={"json": ""}, timeout=TIMEOUT)
        response.raise_for_status()
    except requests.Timeout:
        fail(f"request timed out after {TIMEOUT} s")
    except requests.HTTPError as e:
        fail(f"HTTP error {e.response.status_code} for {URL}")
    except requests.ConnectionError:
        fail("no connection to the server, check your internet")
    except requests.RequestException as e:
        fail(f"request failed: {e}")
    try:
        return response.json()
    except ValueError:
        fail("response is not valid JSON")


def save_cache(rates):
    try:
        CACHE.parent.mkdir(exist_ok=True)
        with CACHE.open("w", encoding="utf-8") as f:
            json.dump({"fetched_at": time.time(), "rates": rates}, f, ensure_ascii=False)
    except OSError as e:
        print(f"warning: cache was not saved: {e}", file=sys.stderr)


def main():
    print(f"{NAME}, {GROUP}")
    cached = read_cache()
    if cached is not None:
        rates, age = cached
        print(f"source: cache (age {age:.0f} s)")
    else:
        rates = fetch_rates()
        save_cache(rates)
        print("source: api (cache saved)")

    by_code = {item.get("cc"): item for item in rates if isinstance(item, dict)}
    try:
        usd, eur = by_code["USD"], by_code["EUR"]
        print(f"currencies: {len(rates)}, USD: {usd['rate']}, EUR: {eur['rate']} "
              f"(exchangedate {usd['exchangedate']})")
    except KeyError:
        fail("USD or EUR not found in data")


if __name__ == "__main__":
    main()