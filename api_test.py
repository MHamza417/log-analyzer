import requests

# Ek public API se IP ki maloomat mangwana
url = "https://ipinfo.io/8.8.8.8/json"
response = requests.get(url, timeout=10)

print("Status code:", response.status_code)

data = response.json()
print("IP:", data.get("ip"))
print("Country:", data.get("country"))
print("Organization:", data.get("org"))
