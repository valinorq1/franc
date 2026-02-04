import requests


r = requests.get("https://sixflagsqiddiyacity.com/en/explore/rides")
with open("example.html", "w", encoding="utf-8") as f:
    f.write(r.text)