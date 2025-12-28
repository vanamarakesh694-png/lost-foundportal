import sqlite3

# Create database (file: lost_found.db)
conn = sqlite3.connect("lost_found.db")
c = conn.cursor()

# Create table for reports
c.execute("""
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    item TEXT NOT NULL,
    description TEXT NOT NULL,
    contact TEXT NOT NULL,
    photo TEXT
)
""")

conn.commit()
conn.close()

print("✅ Database & Table Ready")

