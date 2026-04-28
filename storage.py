import json
import os

FILE_PATH = 'data.json'

def save_all(data):
    with open(FILE_PATH, 'w') as f:
        json.dump(data, f, indent=4)

def load_all():
    if not os.path.exists(FILE_PATH): return []
    with open(FILE_PATH, 'r') as f:
        return json.load(f)