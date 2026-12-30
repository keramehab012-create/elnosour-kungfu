import sqlite3
from pathlib import Path
DB=Path(__file__).with_name('nusour.db')
def initialize():
    with sqlite3.connect(DB) as c:
        c.executescript('''CREATE TABLE IF NOT EXISTS players(id INTEGER PRIMARY KEY, name TEXT NOT NULL, guardian_phone TEXT NOT NULL, progress INTEGER NOT NULL DEFAULT 0 CHECK(progress BETWEEN 0 AND 100)); CREATE TABLE IF NOT EXISTS schedules(id INTEGER PRIMARY KEY, day TEXT NOT NULL, hour TEXT NOT NULL); CREATE TABLE IF NOT EXISTS subscriptions(id INTEGER PRIMARY KEY, player_id INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'pending');''')
if __name__=='__main__':
    initialize()
    print('Local database initialized; not a production server.')
