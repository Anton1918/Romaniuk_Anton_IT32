import sys

import requests

NAME = "Anton Romaniuk"
GROUP = "IT-32"
URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
TIMEOUT = 10


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def find_rate(rates, code):
    for item in rates:
        if item.get("cc") == code:
            return item
    return None


def main():
    print(f"{NAME}, {GROUP}")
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
        rates = response.json()
    except ValueError:
        fail("response is not valid JSON")

    print("status:", response.status_code)
    print("content-type:", response.headers.get("Content-Type"))
    print("currencies:", len(rates))
    for code in ("USD", "EUR"):
        item = find_rate(rates, code)
        if item is None:
            fail(f"{code} not found in the response")
        print(f"{code}: {item['rate']} UAH (exchangedate {item['exchangedate']})")


if __name__ == "__main__":
    main()