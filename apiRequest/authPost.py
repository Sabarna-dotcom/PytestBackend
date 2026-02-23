import requests

header = {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer c9416ebfa6a5937d4bb072d041db902c15ea76b3d28a2149724cf3e218104b01'
}

body = {
  "name": "Sab 123",
  "email": "testxy398y234682364@gmail.com",
  "gender": "male",
  "status": "active"
}

url = 'https://gorest.co.in/public/v2/users'

response = requests.post(url, headers=header, json=body)
print(response.json())

assert response.status_code == 201

getResponse = requests.get(url+'/'+str(response.json()['id']), headers=header)

print(getResponse.json())