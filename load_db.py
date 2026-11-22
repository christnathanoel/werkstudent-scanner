import sqlite3
import os
import json
conn = sqlite3.connect("data/jobs.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        refnr TEXT PRIMARY KEY,
        title TEXT,
        employer TEXT,
        city TEXT,
        date TEXT,
        description TEXT,
        url TEXT)
        """)
for file in os.listdir("data/details"):
    if not file.endswith(".json"):
        continue
    with open (f"data/details/{file}", "r", encoding="utf-8") as f:
        data = json.load(f)
    refnr = data.get("referenznummer")
    title = data.get("stellenangebotsTitel", "")
    employer = data.get("firma")
    locations = []
    for location in data.get("stellenlokationen", []):
        place = location.get("adresse", {}).get("ort")
        if place is None or place in locations:
            continue
        locations.append(place)
    locations.sort()
    city =  "; ".join(locations)
    date = data.get("datumErsteVeroeffentlichung")
    description = data.get("stellenangebotsBeschreibung")
    url = data.get("externeURL") or f"https://www.arbeitsagentur.de/jobsuche/jobdetail/{refnr}" 
    if "werkstudent" in title.lower():
        conn.execute("INSERT OR REPLACE INTO jobs VALUES (?, ?, ?, ?, ?, ?, ?)", (refnr, title, employer, city, date, description, url))
print(conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0])
for row in conn.execute("SELECT DISTINCT city FROM jobs").fetchall():
    print(row[0])
conn.commit()
conn.close()