import requests
url = "https://rest.arbeitsagentur.de/jobboerse/jobsuche-service/pc/v6/jobs"
headers = {"X-API-Key" : "jobboerse-jobsuche"}
params = {"was" : "Werkstudent", "wo" : "Darmstadt", "umkreis" : "25", "angebotsart" : "1"}
resp = requests.get(url, headers= headers, params = params)
print(resp.status_code)
data = resp.json()
print(data.keys())
print(data["maxErgebnisse"])
result = data.get("ergebnisliste", [])
for job in result:
    print (f"Title : {job['stellenangebotsTitel']} - {job['firma']}")
    locations = []
    for location in job["stellenlokationen"]:
        locations.append(location["adresse"]["ort"])
    cities = ", ".join(locations)
    print (f"Location : {cities}")