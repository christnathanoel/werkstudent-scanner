import sqlite3

conn = sqlite3.connect("data/jobs.db")

print(conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0])
print(conn.execute("SELECT COUNT(*) FROM jobs WHERE title NOT LIKE '%werkstudent%'").fetchone()[0])
print(f"Darmstadt : {conn.execute("SELECT COUNT(*) FROM jobs WHERE city LIKE '%Darmstadt%'").fetchone()[0]}")
print(f"Frankfurt : {conn.execute("SELECT COUNT(*) FROM jobs WHERE city LIKE '%Frankfurt%'").fetchone()[0]}")
for row in conn.execute("SELECT refnr, title FROM jobs").fetchall():
    print(row[0], "|", row[1])
conn.close()