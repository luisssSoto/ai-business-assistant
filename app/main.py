from fastapi import FastAPI, HTTPException, Query, Response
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

# Task 1: Add the parameters (Day 13)
# Task 2: Apply the filters (Day 13)
# Task 3: Test (Day 13)
# /companies?industry=technology → 3: IBM, Microsoft, Apple. Lowercase input, capital stored value
@app.get("/companies")
def get_companies(industry: str | None = None, min_employees: int | None = Query(default=None, ge=0)):
    '''Return a list of all the companies in the JSON file'''
    loaded_companies = load_companies("data/companies.json")
    filtered_companies = loaded_companies
    if industry is not None:
        filtered_companies = [company for company in filtered_companies if company.industry.lower() == industry.strip().lower()]
    if min_employees is not None:
        filtered_companies = [company for company in filtered_companies if company.employees >= min_employees]
    return [company.to_dict() for company in filtered_companies]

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

# Task 1: The update model (Day 14)
class CompanyUpdate(BaseModel):
    industry: str | None = Field(default=None, min_length=1)
    employees: int | None = Field(default=None, gt=0)

# Task 2: The POST endpoint 
@app.post("/companies", status_code=201)
def create_company(new_company: CompanyCreate):
    '''Create a company and add it to the list of all the companies in the JSON file'''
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

# Task 3: Test in /docs (Day 12)
# Run uvicorn app.main:app --reload, open http://127.0.0.1:8000/docs, open POST /companies, click on "Try it out", 
# Four cases:
# Valid: {"name": "Netflix", "industry": "Streaming", "employees": 13000} → 201, and then 
# GET /companies/netflix finds it.
# Duplicate: same body but "name": "IBM" → 409
# Tricky: "employees": -5 → 422, rejected by Pydantic before your code
# Missing industry → 422

@app.patch("/companies/{name}")
def update_company(name: str, update: CompanyUpdate):
    '''Update industry and employees properties of a company'''
    changes = update.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=422, detail="No changes provided")
    if any(value is None for value in changes.values()):
        raise HTTPException(status_code=422, detail="Fields cannot be null")
    if "industry" in changes:
        changes["industry"] = changes["industry"].strip()
        if changes["industry"] == "":
            raise HTTPException(status_code=422, detail="Industry cannot be empty")
    loaded_companies = load_companies("data/companies.json")
    found_company = None
    for company in loaded_companies:
        if company.name.lower() == name.strip().lower():
            found_company = company
            for field, value in changes.items():
                setattr(found_company, field, value)
            updated_list_companies = []
            for company in loaded_companies:
                updated_list_companies.append(company.to_dict())
            with open("data/companies.json", "w") as modified_companies:
                json.dump(updated_list_companies, modified_companies, indent=2)
            return found_company.to_dict()
    raise HTTPException(status_code=404, detail="Company not found.")

# Task 3: Test in /docs (Day 14)
# PATCH /companies/netflix with {"employees": 14000} → 200, Netflix now has 14000 employees 
# and industry is still Streaming. Only one field changed
# GET /companies/netflix → confirms 14000 was saved to the file
# PATCH /companies/unknown with {"employees": 100} → 404
# Tricky: PATCH /companies/netflix with {} → 422 No changes provided
# PATCH with {"employees": -5} → 422 from Pydantic

# Task 1: The DELETE endpoint (Day 15)
@app.delete("/companies/{name}", status_code=204)
def delete_company(name: str):
    '''Delete a company'''
    loaded_companies = load_companies("data/companies.json")
    filtered_companies = [company.to_dict() for company in loaded_companies if company.name.lower() != name.strip().lower()]
    if len(filtered_companies) == len(loaded_companies):
        raise HTTPException(status_code=404, detail="Company not found")
    with open("data/companies.json", "w") as modified_companies:
        json.dump(filtered_companies, modified_companies, indent=2)
    return Response(status_code=204)

# Task 2: Test safely in /docs (Day 15)
# POST /companies with {"name": "Temp Company", "industry": "Testing", "employees": 10} → 201. 
# DELETE /companies/temp company → 204, empty response. 
# Small letters on purpose: the match must ignore capitals

    
        
    