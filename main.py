import hashlib
import json
import os

DB = "urls.json"

def load_db():
    if os.path.exists(DB):
        with open(DB) as f:
            return json.load(f)
    return {}

def shorten(url):
    db = load_db()
    key = hashlib.md5(url.encode()).hexdigest()[:6]
    db[key] = url
    with open(DB, "w") as f:
        json.dump(db, f)
    return key

def resolve(key):
    db = load_db()
    return db.get(key, "Not found")

if __name__ == "__main__":
    import sys
    if sys.argv[1] == "shorten":
        print(shorten(sys.argv[2]))
    elif sys.argv[1] == "resolve":
        print(resolve(sys.argv[2]))
