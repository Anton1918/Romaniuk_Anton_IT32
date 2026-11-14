import sys

import requests

NAME = "Anton Romaniuk"
GROUP = "IT-32"
URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT = 10

CITY = "Lutsk"
LATITUDE = 50.7472
LONGITUDE = 25.3254


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    print(f"{NAME}, {GROUP}")
    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "current": "temperature_2m,wind_speed_10m",
    }
    try:
        response = requests.get(URL, params=params, timeout=TIMEOUT)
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
        data = response.json()
        current = data["current"]
        units = data["current_units"]
        temp = current["temperature_2m"]
        wind = current["wind_speed_10m"]
        temp_unit = units["temperature_2m"].replace("°", "")   # лише ASCII для будь-якої консолі
        wind_unit = units["wind_speed_10m"]
    except (ValueError, KeyError, TypeError):
        fail("unexpected response from Open-Meteo")

    print(f"{CITY} ({LATITUDE:.2f}, {LONGITUDE:.2f}): {temp} {temp_unit}, wind {wind} {wind_unit}")
    print(f"time of measurement: {current.get('time', 'unknown')}")


if __name__ == "__main__":
    main()