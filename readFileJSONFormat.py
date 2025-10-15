import json

with open("example.json", "r") as f:
    data = json.load(f)   # turns JSON back into a Python dict
    print(data["name"])   # Alice
