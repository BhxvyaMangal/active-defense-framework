import requests
s = requests.Session()
print(s.post("http://127.0.0.1:5000/login", json={"username": "alice", "password": "Alice@123"}).json())
print(s.get("http://127.0.0.1:5000/data").text[:300], "...")