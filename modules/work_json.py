import json
import os


path = os.path.abspath(os.path.join(__file__, "..", "..", "data.json"))
with open(path, mode="r") as file:
    data = json.load(file)
    print(data)
