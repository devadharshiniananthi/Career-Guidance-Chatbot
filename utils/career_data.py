import json

def get_career_data():
    with open("database/careers.json", "r") as file:
        return json.load(file)