import json
import base64
import requests
import time
import os
with open ("data/raw/darmstadt.json", "r", encoding= "utf-8") as f:
    darmstadt_jobs = json.load (f)
with open ("data/raw/frankfurt.json", "r", encoding= "utf-8") as f:
    frankfurt_jobs = json.load(f)
jobs = darmstadt_jobs + frankfurt_jobs
headers = {"X-API-Key" : "jobboerse-jobsuche"}
dup = set()
for job in jobs:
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