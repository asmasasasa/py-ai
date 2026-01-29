import json
#Turn the dictionary “market_data” provided into a JSON string.”
market_data = {
  "fruits": {
    "apple": {
      "color": "red",
      "price_per_kg": 7,
      "stock": 25
    },
    "banana": {
      "color": "yellow",
      "price_per_kg": 5,
      "stock": 40
    },
    "Orange": {
      "color":'orange',
      "price_per_kg":5,
      "stock":30
    }
  },
  "vegetables": {
    "carrot": {
      "color": "orange",
      "price_per_kg": 4,
      "stock": 30
    },
    "broccoli": {
      "color": "green",
      "price_per_kg": 6,
      "stock": 15
    }
  }
}








a=json.dumps(market_data, indent=4)
print(a)

def average_prices(data):
    return {category: sum(map(lambda x: x["price_per_kg"], items.values())) / len(items)
            for category, items in data.items()}

# Test the function
avg_prices = average_prices(market_data)
print(avg_prices)