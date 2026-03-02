import requests
from bs4 import BeautifulSoup
import urllib.request
import urllib.parse
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ===== GET request =====
url = "https://www.example.com"
response = requests.get(url, verify=False)
print(response.status_code)
print(response)

print(response.status_code)

response = requests.get("https://www.example.com", verify=False)
print(response.content)

# ===== POST request =====
data = {"name": "Salah", "message": "Hello!"}
url = "https://httpbin.org/post"

response = requests.post(url, json=data, verify=False)
response_data = response.json()
print(response_data)

# ===== HTTP Error handling =====
response = requests.get("https://httpbin.org/status/404", verify=False)
if response.status_code != 200:
    print(f"HTTP Error: {response.status_code}")

# ===== Timeout example =====
url = "https://httpbin.org/delay/10"

try:
    response = requests.get(url, timeout=5, verify=False)
except requests.exceptions.Timeout as err:
    print(err)

# ===== Headers example =====
auth_token = "XXXXXXXX"

headers = {
    "Authorization": f"Bearer {auth_token}"
}

url = "https://httpbin.org/headers"
response = requests.get(url, headers=headers, verify=False)
print(response.json())

# ===== Web scraping with BeautifulSoup =====
url = "https://www.example.com"
response = requests.get(url, verify=False)
soup = BeautifulSoup(response.content, "html.parser")

title = soup.title.text
content = soup.find("p").text
links = [a["href"] for a in soup.find_all("a")]

print(title, content, links)

# ===== urllib example =====
data = urllib.parse.urlencode({"key": "value"}).encode("utf-8")
req = urllib.request.Request("https://www.example.com", data=data, method="POST")
try:
    with urllib.request.urlopen(req) as response:
        html = response.read().decode("utf-8")
        print(html)
except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code}")