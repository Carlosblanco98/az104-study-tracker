import json
import os
from datetime import datetime

DATA_FILE = "data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"sessions": [], "applications": [], "active_session": None}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def start_session(data):
    if data["active_session"]:
        print("⚠️  You already have a session running. Stop it first.")
        return
    data["active_session"] = datetime.now().isoformat()
    save_data(data)
    print("✅ Study session started. Go get it Juan!")

def stop_session(data):
    if not data["active_session"]:
        print("⚠️  No active session. Start one first.")
        return
    start = datetime.fromisoformat(data["active_session"])
    end = datetime.now()
    duration = round((end - start).total_seconds() / 60, 2)
    data["sessions"].append({
        "date": end.strftime("%Y-%m-%d"),
        "duration_minutes": duration
    })
    data["active_session"] = None
    save_data(data)
    print(f"✅ Session logged. You studied for {duration} minutes. Solid work.")

def log_application(data):
    company = input("Company name: ")
    role = input("Role title: ")
    data["applications"].append({
        "date": datetime.now().strftime("%Y-%m-%d"),
        "company": company,
        "role": role
    })
    save_data(data)
    print(f"✅ Application to {company} logged. Keep pushing.")

def view_stats(data):
    total_minutes = sum(s["duration_minutes"] for s in data["sessions"])
    total_hours = round(total_minutes / 60, 2)
    total_apps = len(data["applications"])
    print("\n==== YOUR STATS ====")
    print(f"📚 Total AZ-104 study time: {total_hours} hours ({total_minutes} minutes)")
    print(f"💼 Total applications sent: {total_apps}")
    if data["applications"]:
        last = data["applications"][-1]
        print(f"📅 Last application: {last['role']} at {last['company']} on {last['date']}")
    print("====================\n")

def main():
    print("\n==== Juan's Command Center ====")
    data = load_data()
    while True:
        print("\n1. Start study session")
        print("2. Stop study session")
        print("3. Log a job application")
        print("4. View stats")
        print("5. Quit")
        choice = input("\nChoose an option: ")
        if choice == "1":
            start_session(data)
        elif choice == "2":
            stop_session(data)
        elif choice == "3":
            log_application(data)
        elif choice == "4":
            view_stats(data)
        elif choice == "5":
            print("See you tomorrow. Stay consistent. 💪")
            break
        else:
            print("Invalid option. Try again.")

main()