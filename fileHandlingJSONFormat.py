# [program name]
# [your name]
# [date]
# AS Computer Science

import json

# Reading from a JSON file
def readingJsonFile():
    try:
        with open("example.json", "r") as f:
            data = json.load(f)   # turns JSON back into a Python dict
            print(data["name"])   # Alice   
    except Exception as e:
        print("Error occurred:", e )

# Writing to a JSON file
def writingJsonFile(data):
    try:
        with open("example.json", "w") as f:
            json.dump(data, f, indent=4)   # indent=4 makes it pretty
            print('Written data to JSON file')   
    except Exception as e:
        print("Error occurred:", e )

# Main hub of executing code
def main():
    try:
        data = {
            "name": "Alice",
            "age": 25,
            "languages": ["Python", "JavaScript"]
        }
        writingJsonFile(data)
        readingJsonFile()
        
    except Exception as e:
        print("Error occurred:", e )    

if (__name__ == "__main__"):
    main()
