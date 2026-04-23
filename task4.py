import requests
# If we want to daelay for 10 sec
r=requests.get("https://httpbin.org/delay/10", timeout=3)
print(r.status_code)   