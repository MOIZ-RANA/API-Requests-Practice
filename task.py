import requests
# response = requests.get('https://xkcd.com/3234/')
# payload={"username":"Ali", "password":"testing"}
# response = requests.post('https://httpbin.org/post',data=payload)
response = requests.get('https://httpbin.org/basic-auth/Ali/testing', auth=("Ali","testing"))
# print(help(response))
# print(response.text)
# print(dir(response))
# print(response.content)
# with open("comic.png", "wb") as f:
#     f.write(response.content)
# print(response.ok)
# r_dict=response.json()
# print(r_dict["form"])
print(response.text)
