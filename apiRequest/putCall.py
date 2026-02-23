import requests

head = {
    'Accept': 'text/plain'
}

response = requests.get("https://fakerestapi.azurewebsites.net/api/v1/Activities/12", headers=head)

print(response.status_code)
print(response.json())

headerPut = {
    'Accept': 'text/plain',
    'Content-Type': 'application/json'
}

putPayload = {
    "id":15,
    "title":"Test title 15",
    "dueDate":"2023-03-02T17:21:54.164Z",
    "completed":True
}

response = requests.put("https://fakerestapi.azurewebsites.net/api/v1/Activities/12", headers=headerPut, json=putPayload)

print("After Update :")
print(response.status_code)
print(response.json())


