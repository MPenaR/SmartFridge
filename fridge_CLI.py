import argparse
from tinydb import TinyDB, Query
from datetime import datetime

db = TinyDB("fridge.json")
fridge = db.table("fridge")
Food = Query()

# --- Functions ---

def add_food(name, quantity, expires):
    fridge.insert({
        "name": name,
        "quantity": quantity,
        "expires": expires
    })
    print(f"Added {name}")

def list_food():
    for item in fridge.all():
        print(f"{item['name']} | #: {item['quantity']} | expires: {item['expires']}")

def remove_food(name):
    fridge.remove(Food.name == name)
    print(f"Removed {name}")

def expiring_soon(days=3):
    today = datetime.today()
    for item in fridge.all():
        exp_date = datetime.strptime(item["expires"], "%Y-%m-%d")
        if (exp_date - today).days <= days:
            print(f"⚠️ {item['name']} expires on {item['expires']}")

# --- CLI setup ---

parser = argparse.ArgumentParser()
parser.add_argument("action", choices=["add", "list", "remove", "soon"])
parser.add_argument("--name")
parser.add_argument("--quantity", type=int)
parser.add_argument("--expires")
parser.add_argument("--days", type=int, default=3)

args = parser.parse_args()

# --- Commands ---

if args.action == "add":
    add_food(args.name, args.quantity, args.expires)

elif args.action == "list":
    list_food()

elif args.action == "remove":
    remove_food(args.name)

elif args.action == "soon":
    expiring_soon(args.days)