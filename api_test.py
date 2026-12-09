import requests

try:
    response = requests.get("https://api.github.com/users/cxndyyymanoj")

    if response.status_code == 200:
        data = response.json()
        print(data["login"])
        print(data["public_repos"])
    else:
        print("Request failed:", response.status_code)

except requests.exceptions.RequestException:
    print("Could not connect")