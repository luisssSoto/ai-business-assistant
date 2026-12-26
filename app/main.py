from fastapi import FastAPI, HTTPException
from exercises.day8 import load_companies
from pydantic import BaseModel, Field
from exercises.day7 import Company
import json

app = FastAPI(title="AI Business Assistant")

@app.get("/")
def root():
    '''Return a home page'''
    return {"message": "AI Business Assistant API", "status": "ok"}

# Task 1: Two endpoints in app/main.py
@app.get("/companies")
def get_companies():
    '''Return a list of all the companies in the JSON file'''
    loaded_companies = load_companies("data/companies.json")
    companies = []
    for company in loaded_companies:
        companies.append(company.to_dict())
    return companies

# GET /companies/{name} — find one company by name, ignoring capital letters. 
# If not found, raise HTTPException(status_code=404, detail="Company not found")
@app.get("/companies/{name}")
def get_company(name: str):
    '''Return a company according to its name'''
    loaded_companies = load_companies("data/companies.json")
    for company in loaded_companies:
        if company.name.lower() == name.strip().lower():
            return company.to_dict()
    raise HTTPException(status_code=404, detail="Company not found")

# Task 2: Run it
# uvicorn app.main:app --reload

# Task 1: The Pydantic model
class CompanyCreate(BaseModel):
    name: str = Field(min_length=1)
    industry: str = Field(min_length=1)
    employees: int = Field(gt=0)

# Task 2: The POST endpoint
@app.post("/companies", status_code=201)
def create_company(new_company: CompanyCreate):
    name = new_company.name.strip()
    industry = new_company.industry.strip()
    employees = new_company.employees
    if name == "" or industry == "":
        raise HTTPException(status_code=422, detail="Name and industry cannot be empty")
    loaded_companies = load_companies("data/companies.json")
    for company in loaded_companies:
        if company.name.lower() == name.lower():
            raise HTTPException(status_code=409, detail="Company already exists")
    loaded_companies.append(Company(name, industry, employees))
    new_list_companies = []
    for company in loaded_companies:
        new_list_companies.append(company.to_dict())
    with open("data/companies.json", "w") as companies_data:
        json.dump(new_list_companies, companies_data, indent=2)
    return new_list_companies[-1]

# Task 3: Test in /docs
# Run uvicorn app.main:app --reload, open http://127.0.0.1:8000/docs, open POST /companies, click on "Try it out", 
# Four cases:
# Valid: {"name": "Netflix", "industry": "Streaming", "employees": 13000} → 201, and then 
# GET /companies/netflix finds it.
# Duplicate: same body but "name": "IBM" → 409
# Tricky: "employees": -5 → 422, rejected by Pydantic before your code
# Missing industry → 422