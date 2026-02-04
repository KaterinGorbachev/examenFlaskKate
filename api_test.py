import requests
from flask import jsonify


data_api = {}

for i in range(5): 
    data = requests.get('https://futuramaapi.com/api/random/character').json()
    data_api[i] = {**data}

print(data_api)