from sqlalchemy import create_engine, String, Integer, select, func
from sqlalchemy.orm import sessionmaker, DeclarativeBase, mapped_column, Mapped
from exercises.day8 import load_companies
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///data/companies.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)

session_local = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

class CompanyRecord(Base):
    __tablename__ = "companies"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    industry: Mapped[str] = mapped_column(String(30), nullable=False)
    employees: Mapped[int] = mapped_column(Integer, nullable=False)

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "industry": self.industry,
            "employees": self.employees
        }

def init_db():
    '''Create a table and feed the table from .JSON file'''
    Base.metadata.create_all(engine)
    with session_local.begin() as session:
        existing = session.scalar(select(func.count()).select_from(CompanyRecord))
        if not existing:
            loaded_companies = load_companies("data/companies.json")
            for company in loaded_companies:
                new_company = CompanyRecord()
                new_company.name = company.name
                new_company.industry = company.industry
                new_company.employees = company.employees
                session.add(new_company)

def list_companies_db(industry=None, min_employees=None):
    '''Return all companies as dictionaries, ordered by id'''
    stmt = select(CompanyRecord)
    if industry is not None:
        stmt = stmt.where(func.lower(CompanyRecord.industry) == industry.strip().lower())
    if min_employees is not None:
        stmt = stmt.where(CompanyRecord.employees >= min_employees)
    with session_local.begin() as session:
        companies = session.scalars(stmt.order_by(CompanyRecord.id))
        companies_list = []
        for company in companies:
            companies_list.append(company.to_dict())
        return companies_list

def get_company_db(name):
    '''Return one company dictionary or None by matching the name'''
    with session_local.begin() as session:
        company = session.scalar(select(CompanyRecord).where(func.lower(CompanyRecord.name) == name.strip().lower()))
        if company is None:
            return None
        return company.to_dict()

def create_company_db(name, industry, employees):
    '''Create a company object and return it as a dict'''
    new_company = CompanyRecord()
    with session_local.begin() as session:
        new_company.name = name
        new_company.industry = industry
        new_company.employees = employees
        session.add(new_company)
        new_company = new_company.to_dict()
    return new_company

def update_company_db(name, changes):
    '''Update a company object and return it as a dict'''
    with session_local.begin() as session:
        found_company = session.scalar(select(CompanyRecord).where(func.lower(CompanyRecord.name) == name.strip().lower()))
        if found_company is None:
            return None
        for field, value in changes.items():
            setattr(found_company, field, value)
        return found_company.to_dict()

def delete_company_db(name):
    '''Delete a company object and return True otherwise False'''
    with session_local.begin() as session:
        found_company = session.scalar(select(CompanyRecord).where(func.lower(CompanyRecord.name) == name.strip().lower()))
        if found_company is None:
            return False
        session.delete(found_company)
        return True
