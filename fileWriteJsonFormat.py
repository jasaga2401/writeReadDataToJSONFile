import json

data = {
    "name": "Alice",
    "age": 25,
    "languages": ["Python", "JavaScript"]
}

# Writing JSON
with open("example.json", "w") as f:
    json.dump(data, f, indent=4)   # indent=4 makes it pretty
    print('Written data to JSON file')
