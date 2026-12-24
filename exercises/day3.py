from exercises.day2 import companies, find_company
import json

# Create a json file
with open("data/companies.json", "w") as new_json:
        json.dump(companies, new_json, indent=2)

# Read json
with open("data/companies.json", "r") as json_file:
        loaded_companies = json.load(json_file)

# Look up specific data
print(len(loaded_companies))
print(loaded_companies[0]["name"])
print(find_company(loaded_companies, "ubisoft"))
print(find_company(loaded_companies, "Netflix"))
