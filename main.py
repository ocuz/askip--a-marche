import requests, time

url = "https://catalog.roblox.com/v1/search/items/details?Category=11&CreatorName=roblox&salesTypeFilter=1&SortType=2&IncludeNotForSale=true"
log_file = "logs.txt"

with open(log_file, "w", encoding="utf-8") as f:
    cursor = None
    while True:
        r = requests.get(url + (f"&cursor={cursor}" if cursor else ""))
        data = r.json()
        for item in data.get("data", []):
            line = f"{item['id']}:{item['name']}"
            print(line)
            f.write(line + "\n")
            f.flush()
        cursor = data.get("nextPageCursor")
        if not cursor: break
        time.sleep(0.1)
