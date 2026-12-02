from datetime import datetime
import time
import json
import requests

def fetch():
    url = "https://www.arbeitnow.com/api/job-board-api"
    all_jobs = []
    retries = 0
    while url is not None:
        resp = requests.get(url)
        if resp.status_code == 429:
            retries += 1
            if retries > 3:
                print("Gave up after 3 retries:", url)
                break
            print("Rate limited, waiting 10s", url)
            time.sleep(10)
            continue
        if resp.status_code != 200:
            print ("Error:", resp.status_code, url)
            break
        retries = 0
        data = resp.json()
        all_jobs.extend(data["data"])
        url = data["links"]["next"]
        time.sleep(2)
    return all_jobs

def normalize(job):
    made_time = job.get("created_at")
    return {
    "id" : "arbeitnow_"+ job["slug"],
    "source" : "arbeitnow",
    "title" : job.get("title", ""),
    "company" : job.get("company_name", ""),
    "location" : job.get("location", ""),
    "description" : job.get("description", ""),
    "url" : job.get("url", ""),
    "date" : datetime.fromtimestamp(made_time).date().isoformat() if made_time else "",
    "job_types" : " ".join(job.get("job_types", []))
    }

if __name__ == "__main__":
    jobs = fetch()
    print(len(jobs))
    print(normalize(jobs[0]))