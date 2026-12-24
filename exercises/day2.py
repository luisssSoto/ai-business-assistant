from exercises.day1 import companies as companies_names
from random import randint

companies = []
for company in companies_names:
    company_data = {}
    company_data["name"] = company
    if company_data["name"] == "Ubisoft":
        company_data["industry"] = "Gaming"
    elif company_data["name"] == "Amazon":
        company_data["industry"] = "E-commerce"
    else:
        company_data["industry"] = "Technology"
    company_data["employees"] = randint(250_000, 1_000_000)
    companies.append(company_data)


def find_company(companies, name):
    for company in companies:
        if company["name"].lower() == name.lower():
            return company
    return None

def companies_by_industry(companies, industry):
    industry_companies = []
    for company in companies:
        if company["industry"].lower() == industry.lower():
            industry_companies.append(company["name"])
    return industry_companies

if __name__ == "__main__":
    print(find_company(companies, "ibm"))
    print(find_company(companies, "Netflix"))
    print(companies_by_industry(companies, "E-COMMERCe"))
