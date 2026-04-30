from flask import Flask, request
import json
import os

app = Flask(__name__)

DATA_FILE = "licenses.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/")
def home():
    return "License Server Running"

@app.route("/validate", methods=["POST"])
def validate():
    data = request.get_json()
    machine_id = data.get("machine_id")
    license_key = data.get("license_key")

    licenses = load_data()

    for lic in licenses:
        if lic["key"] == license_key:

            # Case 1: unused → bind
            if lic["machine_id"] == "":
                lic["machine_id"] = machine_id
                save_data(licenses)
                return "VALID"

            # Case 2: same machine
            if lic["machine_id"] == machine_id:
                return "VALID"

            # Case 3: used by another machine
            return "INVALID"

    return "INVALID"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)