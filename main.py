import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9"
}

base_url = "https://github.com/search?q=mental+health+ai&type=repositories&p="

all_data = []

def safe_request(url):
    while True:
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            return response

        elif response.status_code == 429:
            print("⚠️ 429 → attente 10s...")
            time.sleep(10)

        else:
            print("Erreur:", response.status_code)
            return None

for page in range(1, 6):
    print(f"Page {page}...")

    url = base_url + str(page)
    response = safe_request(url)

    if response is None:
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    repos = soup.find_all("a", class_="v-align-middle")

    print("Repos trouvés:", len(repos))

    for repo in repos:
        title = repo.text.strip()
        link = "https://github.com" + repo["href"]

        all_data.append({
            "title": title,
            "link": link
        })

    # délai aléatoire pour éviter blocage
    time.sleep(random.uniform(3, 6))

df = pd.DataFrame(all_data)

print(df.head())

df.to_csv("github_repos.csv", index=False)

print("✅ Terminé !")