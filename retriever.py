import json

def load_menu():

    with open("mess_menu.json", "r") as f:
        data = json.load(f)

    return data