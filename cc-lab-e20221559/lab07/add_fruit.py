import json
import requests

url = 'arn:aws:iam::223352799873:role/LabRole'
new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}
final_url = f'{url}/fruit'

response = requests.post(final_url, json=new_fruit).json()
print(json.dumps(response, indent=4))

final_url = f'{url}/fruit/Grapes'
response = requests.get(final_url, params={'color': 'Green'}).json()
print(json.dumps(response, indent=4))