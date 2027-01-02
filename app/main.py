from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, Field
from dotenv import load_dotenv
load_dotenv()

from app.database import init_db, list_companies_db, get_company_db, create_company_db, update_company_db, delete_company_db
from contextlib import asynccontextmanager
from app.ai import ask_ai, summarize_text, AIServiceError
from typing import Literal

@asynccontextmanager
async def lifespan(app):
    init_db()
    yield 

app = FastAPI(title="AI Business Assistant", lifespan=lifespan)

@app.get("/")
def root():
    '''Return a home page'''
    return {"message": "AI Business Assistant API", "status": "ok"}

# GET endpoint
@app.get("/companies")
def get_companies(industry: str | None = None, min_employees: int | None = Query(default=None, ge=0)):
    '''Return a list of all the companies from the DB'''
    return list_companies_db(industry, min_employees)

# GET endpoint
@app.get("/companies/{name}")
def get_company(name: str):
    '''Return a company according to its name from the DB'''
    company = get_company_db(name)
    if company is None:
        raise HTTPException(status_code=404, detail="Company not found")
    return company

# The Pydantic model
class CompanyCreate(BaseModel):
    name: str = Field(min_length=1)
    industry: str = Field(min_length=1)
    employees: int = Field(gt=0)

# The update model (Day 14)
class CompanyUpdate(BaseModel):
    industry: str | None = Field(default=None, min_length=1)
    employees: int | None = Field(default=None, gt=0)

# POST endpoint (Day 18)
@app.post("/companies", status_code=201)
def create_company(new_company: CompanyCreate):
    '''Create a company and add it to the DB'''
    name = new_company.name.strip()
    industry = new_company.industry.strip()
    employees = new_company.employees
    if name == "" or industry == "":
        raise HTTPException(status_code=422, detail="Name and industry cannot be empty")
    if get_company_db(name) is not None:
        raise HTTPException(status_code=409, detail="Company already exists")
    return create_company_db(name, industry, employees)

# PATCH endpoint (Day 18)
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
    found_company = update_company_db(name, changes)
    if found_company is None:
        raise HTTPException(status_code=404, detail="Company not found")
    return found_company

# DELETE endpoint (Day 18)
@app.delete("/companies/{name}", status_code=204)
def delete_company(name: str):
    '''Delete a company'''
    if not delete_company_db(name):
        raise HTTPException(status_code=404, detail="Company not found")
    return Response(status_code=204)

class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=4000)

class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=4000)
    history: list[ChatMessage] = Field(default_factory=list, max_length=20)

class SummarizeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=20000)

@app.post("/chat")
def chat(request: ChatRequest):
    history = []
    question = request.question.strip()
    for message in request.history:
        content = message.content.strip()
        if content == "":
            raise HTTPException(status_code=422, detail="History content cannot be empty")
        history.append({"role": message.role, "content": content})
    if question == "":
        raise HTTPException(status_code=422, detail="Question cannot be empty")
    try:
        return {"answer": ask_ai(question, history)}
    except AIServiceError:
        raise HTTPException(status_code=503, detail="AI service unavailable")


@app.post("/summarize")
def summarize(request: SummarizeRequest):
    text = request.text.strip()
    if not text:
        raise HTTPException(status_code=422, detail="Text cannot be empty")
    try:
        return summarize_text(text)
    except AIServiceError:
        raise HTTPException(status_code=503, detail="AI service unavailable")