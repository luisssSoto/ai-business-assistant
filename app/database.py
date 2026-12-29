from sqlalchemy import create_engine, String, Integer, select, func
from sqlalchemy.orm import sessionmaker, DeclarativeBase, mapped_column, Mapped, Session
from exercises.day8 import load_companies

# Task 1: Create app/database.py (Day 16)
# SessionLocal = sessionmaker(bind=engine) — a factory that makes a new session per operation.
# No global cursor this time; that was the Day 11 lesson.
# A table model CompanyRecord with __tablename__ = "companies" and columns:
# id integer primary key,
# name string unique and not null,
# industry string not null,
# employees integer not null.
# Add a to_dict() method returning name, industry, employees, same shape as your API now.

engine = create_engine(
    "sqlite:///data/companies.db",
    connect_args={"check_same_thread": False},
)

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

# init_db(): create the tables, then seed them from data/companies.json using your
# load_companies — only if the table is empty.
# Tricky case: running init_db() twice must not duplicate the 6 companies or crash
# on the unique name. (Day 16)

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

# Start: stmt = select(CompanyRecord)
# If industry is not None: stmt = stmt.where(func.lower(CompanyRecord.industry) == industry.strip().lower())
# If min_employees is not None: stmt = stmt.where(CompanyRecord.employees >= min_employees)
# Finish: order by id, execute, return dictionaries.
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