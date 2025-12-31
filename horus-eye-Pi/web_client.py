import http.client

conn = http.client.HTTPSConnection("www.uci.edu")

# Add a simple User-Agent header so the server does not reject the request
headers = {
    "User-Agent": "Mozilla/5.0"
}

conn.request("GET", "/", headers=headers)

response = conn.getresponse()
data = response.read().decode("utf-8", errors="ignore")

# Print the first 3 lines of the HTML
lines = data.splitlines()
for line in lines[:3]:
    print(line)

conn.close()
