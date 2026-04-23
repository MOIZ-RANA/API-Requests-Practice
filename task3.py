import requests

r=requests.get("http://httpbin.org/basic-auth/Ali/testing", auth=("Ali", "testing"))
print(r.text)
# if we write Ahmad instead of Ali then there wil nothing displayed
# if we want to check status
# print(r)