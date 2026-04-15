import requests
prompt="Generate a cross-section diagram of a deep-sea hydrothermal vent ecosystem with labeled organisms."
url="https://image.pollinations.ai/prompt/"+ requests.utils.quote(prompt)
img=requests.get(url).content
with open("a.png","wb") as f:
    f.write(img)