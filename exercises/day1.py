companies = ["IBM", "Amazon", "Microsoft", "Ubisoft", "Apple"]
if __name__ == "__main__":
    for i, company in enumerate(companies):
        print(f"{i + 1}. Company {company}")
    print(f"There are {len(companies)} companies in total.")