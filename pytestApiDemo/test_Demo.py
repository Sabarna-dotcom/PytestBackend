import requests

def test_getRequest_validation():

    base_url = "https://jsonplaceholder.typicode.com"

    response = requests.get(base_url + "/posts/1")

    assert response.status_code == 200
    print(response.json())
