import json
import base64
import requests
import time
import os
headers = {"X-API-Key" : "jobboerse-jobsuche"}
dup = set()
for file in os.listdir("data/raw"):
    if not file.endswith(".json"):
        continue
    with open (f"data/raw/{file}", "r", encoding= "utf-8") as f:
        jobs = json.load(f)
        for job in jobs:
            if "werkstudent" not in job.get("stellenangebotsTitel", "").lower():
                continue
        refnr = job["referenznummer"]
        if refnr in dup:
            continue
        dup.add(refnr)
        path = f"data/details/{refnr}.json"
        if os.path.exists(path):
            continue
        encoded = base64.b64encode((job["referenznummer"]).encode()).decode()
        url = f"https://rest.arbeitsagentur.de/jobboerse/jobsuche-service/pc/v4/jobdetails/{encoded}"
        resp = requests.get(url, headers= headers)
        time.sleep(1)
        if resp.status_code != 200:
            print(refnr)
            print(resp.status_code)
            continue
        data = resp.json()
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii= False, indent= 2)