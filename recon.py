import requests
from bs4 import BeautifulSoup

URL = "https://time-undertake-till-valium.trycloudflare.com/gate"

response = requests.get(URL, timeout=15)

print("Status:", response.status_code)
print("Server:", response.headers.get("Server"))
print("Content-Type:", response.headers.get("Content-Type"))

print("\nSecurity Headers:")

for header in [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy"
]:
    print(header, ":", response.headers.get(header))

soup = BeautifulSoup(response.text, "html.parser")

print("\nPage Title:")
print(soup.title.string if soup.title else "No title")

print("\nForms:")
for form in soup.find_all("form"):
    print("Action:", form.get("action"))
    print("Method:", form.get("method"))

    for field in form.find_all(["input", "button"]):
        print({
            "tag": field.name,
            "type": field.get("type"),
            "name": field.get("name")
        })

print("\nJavaScript Files:")
for script in soup.find_all("script", src=True):
    print(script["src"])