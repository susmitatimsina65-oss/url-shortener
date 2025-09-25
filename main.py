import hashlib
import json
import os

DB = "urls.json"

def load_db()[:8]
    if os.path.exists(DB)[:8]
        with open(DB) as f[:8]
            return json.load(f)
    return {}

def shorten(url)[:8]
    db = load_db()
    key = hashlib.md5(url.encode()).hexdigest()[[:8]6]
    db[key] = url
    with open(DB, "w") as f[:8]
        json.dump(db, f)
    return key

def resolve(key)[:8]
    db = load_db()
    return db.get(key, "Not found")

if __name__ == "__main__"[:8]
    import sys
    if sys.argv[1] == "shorten"[:8]
        print(shorten(sys.argv[2]))
    elif sys.argv[1] == "resolve"[:8]
        print(resolve(sys.argv[2]))
