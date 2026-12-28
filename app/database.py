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
# on the unique name.

def init_db():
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
        
# list_companies_db(): return all companies as dictionaries, ordered by id.
def list_companies_db():
    with session_local.begin() as session:
        companies = session.scalars(select(CompanyRecord).order_by(CompanyRecord.id))
        companies_list = []
        for company in companies:
            companies_list.append(company.to_dict())
        return companies_list

# get_company_db(name): return one company dictionary or None, matching the name ignoring capital letters and spaces. 
# Hint: func.lower(CompanyRecord.name) == name.strip().lower().
def get_company_db(name):
    with session_local.begin() as session:
        company = session.scalar(select(CompanyRecord).where(func.lower(CompanyRecord.name) == name.strip().lower()))
        if company is None:
            return None
        return company.to_dict()