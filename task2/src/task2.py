from pathlib import Path
import csv, json
import requests
from requests.exceptions import Timeout, ConnectionError, HTTPError
from dotenv import load_dotenv
import os

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
load_dotenv(ROOT / ".env")

def convert_employee_files():
    with (DATA / "employees.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with (DATA / "employees.json").open("w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    high = [r for r in rows if int(r["salary"]) > 50000]
    with (DATA / "high_earners.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(high)
    print(f"Rows read: {len(rows)} | High earners: {len(high)}")

def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        users = response.json()
        for user in users[:3]:
            print(f'{user["id"]} - {user["name"]} - {user["email"]}')
        # Parse a nested JSON field safely using .get().
        parsed = [
            {
                "id": u.get("id"),
                "name": u.get("name"),
                "city": u.get("address", {}).get("city"),
                "company": u.get("company", {}).get("name"),
            }
            for u in users
        ]
        with (DATA / "users.json").open("w", encoding="utf-8") as f:
            json.dump(parsed, f, indent=2)
    except Timeout:
        print("API request timed out")
    except ConnectionError:
        print("Connection error: check your internet connection")
    except HTTPError as exc:
        print(f"HTTP error: {exc}")

    try:
        missing = requests.get(url + "/9999", timeout=5)
        if missing.status_code == 404:
            print("/users/9999 -> 404 Not found")
        else:
            missing.raise_for_status()
    except Timeout:
        print("404 test request timed out")
    except ConnectionError:
        print("404 test connection error")

if __name__ == "__main__":
    convert_employee_files()
    fetch_users()
