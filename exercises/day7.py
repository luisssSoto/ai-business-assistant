# Task 1: The Company class
import json

class Company:
    def __init__(self, name, industry, employees):
        self.name = name
        self.industry = industry
        self.employees = employees
    
    def describe(self) -> str:
        '''Describe main details about a company'''
        return f"{self.name} ({self.industry}) - {self.employees} employees"

    def is_large(self) -> bool:
        '''Returns True if employees is more than 500,000, else False'''
        return self.employees > 500_000

    def to_dict(self) -> dict:
        '''Returns the company as a dictionary'''
        return {
            "name": self.name,
            "industry": self.industry,
            "employees": self.employees
        }

# Task 2: Load your real data
with open("data/companies.json", "r") as companies:
    loaded_companies = json.load(companies)

companies = []

for loaded_company in loaded_companies:
    company = Company(loaded_company["name"], loaded_company["industry"], loaded_company["employees"])
    companies.append(company)

if __name__ == "__main__":
    for company in companies:
        print(company.describe())
        if company.is_large():
            print(f"{company.name} is one of the largest companies")

# Task 3: Tricky test
new_company = Company("Epic Games", "Gaming", 500_000)
if __name__ == "__main__":
    print(new_company.is_large())