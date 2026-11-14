import math
import sys
from pathlib import Path

import requests

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
EXPENSES = BASE / "data" / "expenses.csv"

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
TIMEOUT = 10


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def total_expenses(path):
    """Сума всіх витрат у гривнях (коментарі, порожні рядки та заголовок пропускаються)."""
    amounts = []
    with path.open(encoding="utf-8-sig") as f:
        for n, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            parts = line.split(";")
            try:
                amount = float(parts[2])
            except (IndexError, ValueError):
                print(f"line {n}: skipped (bad row)", file=sys.stderr)
                continue
            if math.isfinite(amount):
                amounts.append(amount)
    return math.fsum(amounts)


def get_rate(code):
    """Окремий запит з параметром valcode: повертає (курс, дата курсу)."""
    try:
        response = requests.get(URL, params={"valcode": code, "json": ""}, timeout=TIMEOUT)
        response.raise_for_status()
    except requests.Timeout:   # ConnectTimeout теж сюди: перевіряємо раніше за ConnectionError
        fail(f"request timed out after {TIMEOUT} s")
    except requests.HTTPError as e:
        fail(f"HTTP error {e.response.status_code} for {response_url(e)}")
    except requests.ConnectionError:
        fail("no connection to the server, check your internet")
    except requests.RequestException as e:
        fail(f"request failed: {e}")

    try:
        item = response.json()[0]
        return float(item["rate"]), item["exchangedate"]
    except (ValueError, IndexError, KeyError, TypeError):
        fail(f"unexpected response for {code}")


def response_url(error):
    return error.request.url if error.request is not None else URL


def main():
    print(f"{NAME}, {GROUP}")
    if not EXPENSES.is_file():
        fail(f"{EXPENSES} not found")
    try:
        total = total_expenses(EXPENSES)
    except OSError as e:
        fail(str(e))

    usd, usd_date = get_rate("USD")
    eur, eur_date = get_rate("EUR")

    print(f"rate date: {usd_date}")
    print(f"rate USD: {usd}, rate EUR: {eur} (UAH per 1 unit)")
    print(f"total: {total:.2f} UAH = {total / usd:.2f} USD = {total / eur:.2f} EUR")


if __name__ == "__main__":
    main()