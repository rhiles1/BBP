import json

def JsonSave(data):
    with open('data.json', 'w') as outfile:
        json.dump(data, outfile, indent=4)
