# DoorDash Scraper API

Scrape DoorDash with a JSON API. This repo has working Python examples for DataGuru's DoorDash scraper APIs: DoorDash Restaurant Details and DoorDash Restaurant Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## DoorDash APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [DoorDash Restaurant Details](#doordash-restaurant-details) | Get a DoorDash restaurant from its URL, including cuisine tags, rating and review count, price level, address and coordinates, phone, website, opening and delivery hours, ordering status, service options, photos, the full menu with prices and photos, and recent reviews. | $0.0022 | [https://dataguru.cc/apis/doordash-restaurant-details/](https://dataguru.cc/apis/doordash-restaurant-details/) |
| [DoorDash Restaurant Search](#doordash-restaurant-search) | Find top DoorDash restaurants delivering in a US city, optionally for a cuisine, dish or name, with ratings, review counts, price level, categories, address, coordinates, delivery time and fee, popular dishes with prices and recent reviews. | $0.0012 | [https://dataguru.cc/apis/doordash-restaurant-search/](https://dataguru.cc/apis/doordash-restaurant-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/doordash-scraper-api.git
cd doordash-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py doordash-restaurant-details
```

## Examples

Every example covers all 2 DoorDash APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O doordash.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### DoorDash Restaurant Details

Get a DoorDash restaurant from its URL, including cuisine tags, rating and review count, price level, address and coordinates, phone, website, opening and delivery hours, ordering status, service options, photos, the full menu with prices and photos, and recent reviews.

- Endpoint: `POST https://api.dataguru.cc/api/v1/doordash/restaurants/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/doordash-restaurant-details/
- Documentation: https://dataguru.cc/documentation/doordash-restaurant-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `restaurant_url` | string | yes | Full DoorDash restaurant URL (e.g. https://www.doordash.com/store/starbelly-san-francisco-2324/). |

**Response fields:** `store_id`, `name`, `url`, `description`, `summary`, `tags`, `rating`, `review_count`, `review_count_display`, `price_level`, `price_range`, `currency`, `timezone`, `address`, `latitude`, `longitude`, `phone`, `website`, `is_open`, `status_text`, `hours`, `delivery_hours`, `offers_delivery`, `offers_pickup`, `offers_group_order`, `offers_catering`, `offers_scheduling`, `dashpass_partner`, `business`, `city_url`, `images`, `photo_count`, `menu_name`, `menu_hours`, `menu_item_count`, `menu`, `reviews`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/doordash/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.doordash.com/store/starbelly-san-francisco-2324/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "store_id": "2324",
  "name": "Starbelly",
  "url": "https://www.doordash.com/store/starbelly-san-francisco-2324/",
  "description": "New American-Italian",
  "summary": "Pizza, Fried Chicken, Spaghetti",
  "tags": [
    "American (New)",
    "Beer",
    "Dinner",
    "Pizza",
    "Breakfast & Brunch"
  ],
  "rating": 4.7,
  "review_count": 2483,
  "review_count_display": "2k+",
  "price_level": 2,
  "price_range": "$$",
  "currency": "USD",
  "timezone": "US/Pacific",
  "address": {
    "full": "3583 16th Street, San Francisco, CA 94114, USA",
    "street": "3583 16th Street",
    "city": "San Francisco",
    "state": "CA",
    "country": "US"
  },
  "latitude": 37.764165,
  "longitude": -122.432617,
  "phone": "+1 555-0100",
  "website": "https://www.starbellysf.com/",
  "is_open": false,
  "status_text": "",
  "hours": [
    {
      "day": "Monday",
      "hours": [
        "11:30 AM - 9 PM"
      ]
    },
    {
      "day": "Tuesday",
      "hours": [
        "11:30 AM - 9 PM"
      ]
    },
    {
      "day": "Wednesday",
      "hours": [
        "11:30 AM - 9 PM"
      ]
    }
  ],
  "delivery_hours": [
    {
      "day": "Monday",
      "hours": [
        "11:30 AM - 8:40 PM"
      ]
    },
    {
      "day": "Tuesday",
      "hours": [
        "11:30 AM - 8:40 PM"
      ]
    },
    {
      "day": "Wednesday",
      "hours": [
        "11:30 AM - 8:40 PM"
      ]
    }
  ],
  "offers_delivery": true,
  "offers_pickup": true,
  "offers_group_order": true,
  "offers_catering": false,
  "offers_scheduling": true,
  "dashpass_partner": true,
  "business": {
    "id": "2120",
    "name": "Starbelly",
    "url": "https://www.doordash.com/business/starbelly-2120/"
  },
  "city_url": "https://www.doordash.com/food-delivery/san-francisco-ca-restaurants/",
  "images": [
    "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/restaurant/cover/Starbelly.png",
    "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/restaurant/cover_square/e1969e97-a4aa-42c2-bcf1-b55054d9aee3.png",
    "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/store/header/2120.jpg",
    "https://img.cdn4dd.com/u/media/290656b8-6c58-44cf-ad1a-9f99959777f7-npp.jpg",
    "https://img.cdn4dd.com/u/media/e94146d9-47b7-449a-b471-9dff3e8e0b2e-npp.jpg"
  ],
  "photo_count": 13,
  "menu_name": "Full Menu",
  "menu_hours": "11:30 AM - 8:40 PM",
  "menu_item_count": 8,
  "menu": [
    {
      "category_id": "popular-items",
      "name": "Most Ordered",
      "description": "The most commonly ordered items and dishes from this store",
      "items": [
        {
          "item_id": "19491969700",
          "name": "COCA COLA",
          "description": "Mexican coke",
          "price": 5.0,
          "price_text": "$5.00",
          "original_price_text": "",
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/8ac24e79-791e-4b2d-b550-9db5c402a7d2-retina-large.png",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        }
      ]
    },
    {
      "category_id": "category-155082755",
      "name": "Na Bev",
      "description": "",
      "items": [
        {
          "item_id": "44646895891",
          "name": "COKE ZERO",
          "description": "A refreshing cola with zero sugar, offering the classic taste of Coca-Cola without the calories.",
          "price": 5.0,
          "price_text": "$5.00",
          "original_price_text": "",
          "image": "",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        },
        {
          "item_id": "19491969700",
          "name": "COCA COLA",
          "description": "Mexican coke",
          "price": 5.0,
          "price_text": "$5.00",
          "original_price_text": "",
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/8ac24e79-791e-4b2d-b550-9db5c402a7d2-retina-large.png",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        }
      ]
    },
    {
      "category_id": "category-424662085",
      "name": "For To Go Orders",
      "description": "",
      "items": [
        {
          "item_id": "45006752884",
          "name": "UTENSILS & NAPKINS",
          "description": "Add 1 set per person",
          "price": 0.25,
          "price_text": "$0.25",
          "original_price_text": "",
          "image": "",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        },
        {
          "item_id": "45006752885",
          "name": "DRINKING STRAW",
          "description": "",
          "price": 0.0,
          "price_text": "",
          "original_price_text": "",
          "image": "",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        }
      ]
    }
  ],
  "reviews": [
    {
      "author": "Lizzie W",
      "rating": 5,
      "text": "Always amazing I love starbelly when i want to treat myself and really enjoy dinner but PLEASE bring back the garlicky squash dumplings from the fall those were some of the best things I've ever had"
    },
    {
      "author": "Lilbees B",
      "rating": 1,
      "text": "I was really excited to order in the new Starbelly salad. I had taken people to eat there a week prior and absolutely loved the salad and the food. This salad was awful. $22 dollars for a clump of mixed greens, barely a teaspoon or f feta, slimy pickled onions, a sprinkle of pepitos and a particularly unappetizing wayward old brown romain lettuce core. I won't be ordering in again. What a…"
    },
    {
      "author": "Oleg P",
      "rating": 2,
      "text": "Food arrived on time and warm. Chicken was not possible to eat due to salt concentration.\nBread was packaged into a plastic ball like trash.\nLast time I am having food at this place."
    }
  ],
  "time_taken": 6.5,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "DoorDash Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### DoorDash Restaurant Search

Find top DoorDash restaurants delivering in a US city, optionally for a cuisine, dish or name, with ratings, review counts, price level, categories, address, coordinates, delivery time and fee, popular dishes with prices and recent reviews.

- Endpoint: `POST https://api.dataguru.cc/api/v1/doordash/restaurants/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/doordash-restaurant-search/
- Documentation: https://dataguru.cc/documentation/doordash-restaurant-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `city` | string | yes | US city and two-letter state code, e.g. "San Francisco, CA" or "Austin, TX". |
| `limit` | integer | no | Maximum number of restaurants to return (1-50). Default: `50`. |
| `query` | string | no | Optional cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "tacos". Leave empty to list the city's top restaurants. |

**Response fields:** `city`, `query`, `match_type`, `title`, `count`, `search_url`, `restaurants`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/doordash/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "San Francisco, CA"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "city": "San Francisco, CA",
  "query": "pizza",
  "match_type": "cuisine",
  "title": "Order the best Pizza near San Francisco, CA",
  "count": 50,
  "search_url": "https://www.doordash.com/food-delivery/san-francisco-ca-restaurants/pizza/",
  "restaurants": [
    {
      "store_id": "66848",
      "name": "Supremo Taliana Pizza",
      "url": "https://www.doordash.com/store/supremo-taliana-pizza-san-francisco-66848/",
      "rating": 4.1,
      "review_count": 1058,
      "review_count_display": "1k+",
      "price_level": 1,
      "categories": [
        "Pizza",
        "Sandwiches"
      ],
      "city": "San Francisco",
      "address": {
        "full": "87 6th St, San Francisco, CA 94103, USA",
        "street": "87 6th Street",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "",
        "country": "United States"
      },
      "latitude": 37.781282,
      "longitude": -122.408878,
      "eta_minutes": 39,
      "distance": "0.9 mi",
      "delivery_fee": "$0 delivery fee",
      "dashpass_eligible": false,
      "offers_pickup": false,
      "sponsored": false,
      "logo": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/02e9cfcf-4c4e-47df-bcfd-3698a84d7e46-retina-large.JPG",
      "popular_items": [
        {
          "item_id": "7811059",
          "name": "Basic Pizza 16\" Large",
          "description": "Six pieces. Bread with cheese in the inside.",
          "price": 24.96,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/02e9cfcf-4c4e-47df-bcfd-3698a84d7e46-retina-large.JPG"
        },
        {
          "item_id": "7807232",
          "name": "Chicken Buffalo Wings",
          "description": "Spicy chicken wings served with ranch dressing.",
          "price": 14.42,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photos/5bf8e6ab-2a5d-4e63-8610-a26cd9d8a486-retina-large.jpg"
        }
      ],
      "reviews": [
        {
          "author": "Zack G",
          "rating": 5,
          "date": "10/05/22",
          "text": "i would die for this deep dish crust and i think about it often,"
        },
        {
          "author": "Peter W",
          "rating": 1,
          "date": "11/01/24",
          "text": "One of the few spots open at 3am. Decided to try their Fettuccine Alfredo Shrimp with garlic bead and was very disappointed. Noodles were overcooked so they were stuck together and unable to be pulled apart. It was like lasagna. Portion was also way too small for $23."
        }
      ],
      "position": 1
    },
    {
      "store_id": "46605145",
      "name": "Bozzo's Pizza 24/7",
      "url": "https://www.doordash.com/store/bozzos-pizza-24%2F7-san-francisco-46605145/",
      "rating": 4.4,
      "review_count": 12,
      "review_count_display": "10+",
      "price_level": 2,
      "categories": [
        "American",
        "Casual Dining"
      ],
      "city": "San Francisco",
      "address": {
        "full": "43 1/2 The Embarcadero, San Francisco, CA 94133, USA",
        "street": "43 1/2 The Embarcadero",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "",
        "country": "United States"
      },
      "latitude": 37.8091107,
      "longitude": -122.4148659,
      "eta_minutes": 57,
      "distance": "3.2 mi",
      "delivery_fee": "$0 delivery fee",
      "dashpass_eligible": false,
      "offers_pickup": false,
      "sponsored": false,
      "logo": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/store/header/cb155fe4-df43-473b-9285-7f93aeb78f21.png",
      "popular_items": [
        {
          "item_id": "44430363064",
          "name": "*Double Crab Legs",
          "description": "In our garlic paprika butter sauce",
          "price": 44.99,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/7e69a49c-8231-47d0-a5b9-dc423431db5b-retina-large.jpg"
        },
        {
          "item_id": "44430363058",
          "name": "*Crab Legs",
          "description": "In our garlic paprika butter sauce",
          "price": 24.99,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/88613102-a538-4ab8-97f5-37fd04879e4d-retina-large.png"
        }
      ],
      "reviews": [
        {
          "author": "Sam M",
          "rating": 5,
          "date": "11/05/26",
          "text": "Love the MINIMUM ORDER 3 OR MORE MINI PIZZAS➡️\nThe mortadella is my fav!! And *Garlic Fries"
        },
        {
          "author": "Phuong Minh B",
          "rating": 2,
          "date": "11/16/26",
          "text": "Taste like nothing. Like the crabs are left soo long in the freezer, all the flavors are gone. And both crabs and fries are too oily"
        }
      ],
      "position": 2
    },
    {
      "store_id": "662393",
      "name": "McDonald's",
      "url": "https://www.doordash.com/store/mcdonalds-san-francisco-662393/",
      "rating": 4.3,
      "review_count": 16064,
      "review_count_display": "16k+",
      "price_level": 1,
      "categories": [
        "American",
        "Fast Food"
      ],
      "city": "San Francisco",
      "address": {
        "full": "345 Bay Shore Blvd, San Francisco CA 94124-1529, United States",
        "street": "345 Bay Shore Blvd",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "",
        "country": "United States"
      },
      "latitude": 37.742158,
      "longitude": -122.405304,
      "eta_minutes": 43,
      "distance": "3.4 mi",
      "delivery_fee": "$0 delivery fee",
      "dashpass_eligible": false,
      "offers_pickup": false,
      "sponsored": false,
      "logo": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/642045cc-0bd0-4f3c-8e79-d0e13366243d-retina-large.png",
      "popular_items": [
        {
          "item_id": "6570967287",
          "name": "McChicken®",
          "description": "It’s a classic for a reason. Savor the satisfying crunch of our juicy chicken patty, topped with shredded lettuce and just the right amount of creamy mayonnaise, all served on a perfectly toasted bun.",
          "price": 4.34,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/6ee20b1c-954d-459a-b661-6a071f26df3d-retina-large.jpg"
        },
        {
          "item_id": "6570956216",
          "name": "10 pc. Chicken McNuggets®",
          "description": "Tender, juicy Chicken McNuggets with your favorite dipping sauces.",
          "price": 7.13,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/a7e536f2-3989-4c4c-8299-8d959dad0263-retina-large.jpg"
        }
      ],
      "reviews": [
        {
          "author": "Elle H",
          "rating": 5,
          "date": "07/27/23",
          "text": "I always het quarter pounders just meat, cheese and bread for my dogs now and then as a treat. Looked perfect, meat was so juicy..always perfect..dogs were in heaven, can't beat the price. I get the plain Sunday and Coffee. Honestly their coffee is so good, so much better than Phil'z coffee which is close to my house Or Starbucks. Black and i put Stevia in to sweeten. Delicious and only 80 cents."
        },
        {
          "author": "angelita j",
          "rating": 2,
          "date": "01/09/26",
          "text": "I ordered a LARGE fish fillet meal, including large fries and drink, what I got was definitely not large it was barely medium, and had a ton of tartar sauce. Which means that I paid more for this meal than it cost! Did not appreciate that at all. I ordered it because I actually went through the drive-through just a couple of days ago and ordered the same thing except it was large and it was…"
        }
      ],
      "position": 3
    }
  ],
  "time_taken": 1.91,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "DoorDash Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
