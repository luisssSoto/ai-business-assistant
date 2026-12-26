from fastapi import FastAPI, HTTPException
from exercises.day8 import load_companies

app = FastAPI(title="AI Business Assistant")

@app.get("/")
def root():
    '''Return a home page'''
    return {"message": "AI Bussines Assistant API", "status": "ok"}

# GET /companies — load companies from data/companies.json with your load_companies, 
# return a list of dictionaries using to_dict()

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