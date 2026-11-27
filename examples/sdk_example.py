"""DoorDash scraper API: DataGuru Python SDK example.

Runs DataGuru's DoorDash APIs and prints the JSON they return:
  - DoorDash Restaurant Details: $0.0022 per successful request ($2.20 per 1,000)
  - DoorDash Restaurant Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py doordash-restaurant-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def doordash_restaurant_details(dg):
    """DoorDash Restaurant Details: Get a DoorDash restaurant from its URL, including cuisine tags, rating and review count, price level, address and coordinates, phone, website, opening and delivery hours, ordering status, service options, photos, the full menu with prices and photos, and recent reviews."""
    return dg.call(
        "doordash-restaurant-details",
        restaurant_url="https://www.doordash.com/store/starbelly-san-francisco-2324/",
    )


def doordash_restaurant_search(dg):
    """DoorDash Restaurant Search: Find top DoorDash restaurants delivering in a US city, optionally for a cuisine, dish or name, with ratings, review counts, price level, categories, address, coordinates, delivery time and fee, popular dishes with prices and recent reviews."""
    return dg.call(
        "doordash-restaurant-search",
        city="San Francisco, CA",
    )


EXAMPLES = {
    "doordash-restaurant-details": doordash_restaurant_details,
    "doordash-restaurant-search": doordash_restaurant_search,
}
DEFAULT = ['doordash-restaurant-details', 'doordash-restaurant-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
