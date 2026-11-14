import requests
import time
import json
def fetch_city(city):
    url = "https://rest.arbeitsagentur.de/jobboerse/jobsuche-service/pc/v6/jobs"
    headers = {"X-API-Key" : "jobboerse-jobsuche"}
    params = {"was" : "Werkstudent", "wo" : city , "umkreis" : "25", "angebotsart" : "1"}
    all_jobs = []
    page = 1
    while True:
        params["page"] = page
        resp = requests.get(url, headers= headers, params= params)
        data = resp.json()
        result = data.get("ergebnisliste", [])
        all_jobs.extend(result)
        if not result:
            break
        page += 1
        time.sleep(1)
    print(city, len(all_jobs))
    return all_jobs

def save_json(data, path):
    with open (path, "w", encoding= "utf-8") as f:
        json.dump(data, f,  ensure_ascii= False, indent= 2)

cities = ["Darmstadt", "Frankfurt"]
for city in cities:
    jobs = fetch_city(city)
    save_json(jobs, f"data/raw/{city.lower()}.json")