import requests
r=requests.get("https://jsonplaceholder.typicode.com/users")
print(r.json())
