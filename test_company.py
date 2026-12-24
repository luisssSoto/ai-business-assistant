from exercises.day7 import Company
from exercises.day8 import load_companies
import json

# Task 1: Test the Company class — import from day7
def test_describe():
    company = Company("Salesforce", "Technology", 689_034)
    assert company.describe() == "Salesforce (Technology) - 689034 employees"

def test_is_large_true():
    company = Company("Salesforce", "Technology", 689_034)
    assert company.is_large() is True

def test_is_large_boundary():
    company = Company("Salesforce", "Technology", 500_000)
    assert company.is_large() is False

def test_to_dict():
    company = Company("Salesforce", "Technology", 500_000)
    assert company.to_dict() == {
            "name": "Salesforce",
            "industry": "Technology",
            "employees": 500_000
        }

# Task 2: Test the safe loader — import from day8
def test_load_missing_file():
    assert load_companies("file_does_not_exist.json") == []

def test_load_bad_rows(tmp_path):
    file = tmp_path / "data.json"
    data = [{"name": "Facebook", "industry": "Technology", "employees": 1000000},
            {"name": "Google", "industry": "Technology"},
            {"name": "GitHub", "industry": "Technology", "employees": -1}
            ]
    file.write_text(json.dumps(data))
    assert len(load_companies(str(file))) == 1 

