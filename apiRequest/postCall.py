import requests

headers = {
    "Accept": "text/plain",
    "Content-Type": "application/json",
}

request_payload = {
    "id":14587,
    "title":"api testing",
    "dueDate":"2023-03-01T17:55:22.097Z",
    "completed":True
}

response = requests.post("https://fakerestapi.azurewebsites.net/api/v1/Activities", headers=headers, json=request_payload)

data = response.json()
print(data['id'])

print(response.status_code)
print(response.json())

assert response.status_code == 200