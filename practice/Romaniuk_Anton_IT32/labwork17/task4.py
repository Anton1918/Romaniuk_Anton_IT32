"""Завдання 4: демонстрація обробки трьох помилок із task2.py без ручних змін коду.

Обробка помилок реалізована в task2.py (функція get_rate). Тут вона запускається
для трьох ситуацій: немає з'єднання, неіснуюча адреса (404) і таймаут.
"""
import task2

NAME = "Anton Romaniuk"
GROUP = "IT-32"

SCENARIOS = [
    # (назва, URL, таймаут)
    ("1) no connection (unreachable address) -> ConnectionError", "http://127.0.0.1:9/exchange", 3),
    ("2) wrong path -> 404 -> HTTPError", task2.URL + "_missing", 10),
    ("3) timeout=0.001 -> Timeout", task2.URL, 0.001),
]


def main():
    print(f"{NAME}, {GROUP}")
    for title, url, timeout in SCENARIOS:
        task2.URL, task2.TIMEOUT = url, timeout
        print(f"\n{title}")
        try:
            task2.get_rate("USD")
            print("unexpected: request succeeded")
        except SystemExit as e:        # task2.fail() викликає sys.exit(1)
            print(f"exit code: {e.code}")


if __name__ == "__main__":
    main()