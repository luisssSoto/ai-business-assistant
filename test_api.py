from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "AI Business Assistant API", "status": "ok"}

def test_get_company_ignores_capitals():
    response = client.get("/companies/netFLIX")
    assert response.status_code == 200
    assert response.json() == {"name": "Netflix",
                               "industry": "Streaming",
                               "employees": 14000}

def test_get_unknown_company():
    response = client.get("/companies/unknown")
    assert response.status_code == 404
    assert response.json() == {'detail': "Company not found"}
 
def test_filter_companies():
    response = client.get(f"/companies", params={"industry": "techNology", "min_employees": 500000})
    assert response.status_code == 200
    assert response.json() == [{"name": "IBM",
                               "industry": "Technology",
                               "employees": 865012}]

def test_create_duplicate():
    response = client.post("/companies", json={"name":"IBM", "industry": "Technology", "employees": 10})
    assert response.status_code == 409
    assert response.json() == {"detail": "Company already exists"}

def test_create_invalid_employees():
    response = client.post("/companies", json={"name": "No Emp Company", "industry": "Test", "employees": -5})
    assert response.status_code == 422
    assert response.json() ==  {
  "detail": [
    {
      "type": "greater_than",
      "loc": [
        "body",
        "employees"
      ],
      "msg": "Input should be greater than 0",
      "input": -5,
      "ctx": {
        "gt": 0
      }
    }
  ]
}
    
def test_company_lifecycle():
    response = client.post("/companies", json={"name": "Pytest Company", "industry": "Testing", "employees": 10})
    assert response.status_code == 201
    assert response.json() == {"name": "Pytest Company",
                               "industry": "Testing",
                               "employees": 10}
    response = client.patch("/companies/Pytest Company", json={"employees": 20})
    assert response.status_code == 200
    assert response.json() == {"name": "Pytest Company",
                               "industry": "Testing",
                               "employees": 20}
    response = client.delete("/companies/Pytest Company")
    assert response.status_code == 204
    response = client.get("/companies/Pytest Company")
    assert response.status_code == 404
    assert response.json() == {'detail': "Company not found"}