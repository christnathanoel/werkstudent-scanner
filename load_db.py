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
    with open (f"data/details/{file}", "r", encoding="utf-8") as f:
        data = json.load(f)
    refnr = data.get("referenznummer")
    title = data.get("stellenangebotsTitel")
    employer = data.get("firma")
    locations = []
    for location in data.get("stellenlokationen", []):
        place = location["adresse"]["ort"]
        locations.append(place)
    city =  ", ".join(locations)
    date = data.get("datumErsteVeroeffentlichung")
    description = data.get("stellenangebotsBeschreibung")
    url = data.get("externeURL")
    conn.execute("INSERT OR IGNORE INTO jobs VALUES (?, ?, ?, ?, ?, ?, ?)", (refnr, title, employer, city, date, description, url))
conn.commit()
conn.close()