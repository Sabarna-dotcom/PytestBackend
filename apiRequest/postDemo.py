import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"

json_file = open('apiRequest/user.json', 'r')
json_payload = json.load(json_file)

response = requests.post(url, json=json_payload)

print(response.status_code)
print(response.json())