import requests
img_url = "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Python-logo-notext.svg/230px-Python-logo-notext.svg.png"

response = requests.get(img_url)
with open("python_logo.png", "wb") as f:
    f.write(response.content)
    