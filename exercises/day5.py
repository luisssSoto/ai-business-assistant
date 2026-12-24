import requests, json

# 1. Ask GitHub for one company
ans = requests.get("https://api.github.com/orgs/microsoft")
print(f"status code: {ans.status_code}")

json_data = ans.json()

print(f"Company name: {json_data['name']}")
print(f"repos: {json_data['public_repos']}")
print(f"followers: {json_data['followers']}")

# 2. Make a general function to do the last process
def get_github_company(username):
    '''Returns a dictionary with name, public_repos, and followers'''
    url = "https://api.github.com/orgs/" + username
    ans = requests.get(url)
    if ans.status_code != 200:
        return None
    json_data = ans.json()
    company_info = {
        "name": json_data["name"],
        "public_repos": json_data["public_repos"],
        "followers": json_data["followers"]
    }
    return company_info

print(get_github_company("microsoft"))
print(get_github_company("ibm"))
print(get_github_company("this-company-does-not-exist-12345"))

# 3. Save the results to a .json file
name_companies = ["microsoft", "ibm", "apple"]
companies = []
for name in name_companies:
    companies.append(get_github_company(name))

with open("data/github_companies.json", "w") as github_companies:
    json.dump(companies, github_companies, indent=2)