import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")
USERNAME = os.getenv("USERNAME")
ID = os.getenv("ID")

pixela_endpoint = "https://pixe.la/v1/users"
pixela_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}
# response = requests.post(url=pixela_endpoint, json=pixela_params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"
graph_params = {
    "id": ID,
    "name": "My Study Tracker",
    "unit": "minute",
    "type": "int",
    "color": "sora"
}
headers = {
    "X-USER-TOKEN": TOKEN
}

# response = requests.post(url=graph_endpoint, json=graph_params, headers=headers)
# print(response.text)

pixel_endpoint = f"{graph_endpoint}/{ID}"

today = datetime.now()
date_formatted = today.strftime("%Y%m%d")

pixel_configs = {
    "date": date_formatted,
    "quantity": input("How much have you study today?"),
}
response = requests.post(url=pixel_endpoint, json=pixel_configs, headers=headers)
print(response.text)

update_endpoint = f"{pixel_endpoint}/{date_formatted}"
update_configs = {
    "quantity": "6"
}
# response = requests.put(url=update_endpoint, json=update_configs, headers=headers)
# print(response.text)

# response = requests.delete(url=update_endpoint, headers=headers)
# print(response.text)
