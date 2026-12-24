import sqlite3, json

# Task 1: Create the database

conn = sqlite3.connect("data/companies.db")
cursor = conn.cursor()

with open("data/companies.json", "r") as companies_json:
    companies = json.load(companies_json)

cursor.execute("""
    CREATE TABLE IF NOT EXISTS companies (
        id INTEGER PRIMARY KEY,
        name TEXT,
        industry TEXT,
        employees INTEGER
        )
""")

# for company in companies:
#     cursor.execute(
#         "INSERT INTO companies (name, industry, employees) VALUES (?, ?, ?)",
#         (company["name"], company["industry"], company["employees"])
#     )

conn.commit()

# Task 2: Ask questions with SQL

cursor.execute("""
    SELECT id, name, industry, employees
    FROM companies
    WHERE industry = ?
    ORDER BY id
    """,
    ("Technology",)
)
print(cursor.fetchall())

cursor.execute("""
    SELECT name, employees
    FROM companies
    WHERE employees = (SELECT MAX(employees) FROM companies)
    ORDER BY id
    LIMIT 1
    """,
)
print(cursor.fetchall())

cursor.execute("""
    SELECT AVG(employees)
    FROM companies""")
print(cursor.fetchone())

# Task 3: Tricky test — search function

def find_company_sql(name):
    name = name.strip()
    cursor.execute("""
    SELECT id, name, industry, employees
    FROM companies
    WHERE LOWER(name) = LOWER(?)
    ORDER BY employees ASC
    """,
    (name,)
    )
    return cursor.fetchone() or None

print(find_company_sql("ubisoft"))
print(find_company_sql("Netflix"))

conn.close()