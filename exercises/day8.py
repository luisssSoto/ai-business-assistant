# Task 1: A safe loader function
from exercises.day7 import Company
import json

def load_companies(path) -> list[Company]:
    '''Returns a list of Company objects'''
    try:
        with open(path, "r") as companies:
            loaded_companies = json.load(companies)
            companies = []
            # Task 2: Validate each company
            for company in loaded_companies:
                if not all(key in company for key in ("name", "industry", "employees")):
                    print(f"Company: {company["name"]} is missing some properties (name, industry, employees)")
                elif not isinstance(company["employees"], int):
                    print(f"Company: {company["name"]} employees is not a number")
                elif company["employees"] < 0:
                    print(f"Company: {company["name"]} has negative employees")
                else:
                    companies.append(Company(company["name"], company["industry"], company["employees"])) 
    except FileNotFoundError as e:
        print(f"Error: {e.errno} the file was not found")
        return []
    except json.JSONDecodeError as e:
        print(f"Error: {e} there was a problem by decoding the .json file")
        return []
    return companies

#Task 3: Tricky tests
if __name__ == "__main__":
    print(len(load_companies("bad_companies.json")))
    print(len(load_companies("companies.json")))
    print(len(load_companies("no_file.json")))      