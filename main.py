import requests
import os
import random
from dotenv import find_dotenv, load_dotenv
from datetime import datetime, timedelta

dot_path = find_dotenv()
loaded = load_dotenv(dot_path)
print("Looking for .env at:", dot_path)
print("Loaded:", loaded)
TOKEN = os.getenv("TOKEN")
USERNAME = "test5user"
GRAPH_ID = "graph1"
QUANTITY = str(random.uniform(8.0,  160.0))
BEGINNING_DATE = datetime(2025, 1, 1).strftime("%Y%m%d") 
TODAY_DATE = datetime.now().strftime("%Y%m%d")

headers = {
    "X-USER-TOKEN": TOKEN,
}

pixala_endpoint = "https://pixe.la/v1/users"
user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

# respond = requests.post(url=pixala_endpoint, json=user_params)
# print(respond.text)

graph_endpoint = f"{pixala_endpoint}/{USERNAME}/graphs"
graph_config = {
    "id": GRAPH_ID,
    "name": "Cycling Graph",
    "unit": "km",
    "type": "float",
    "color": "sora"
}

# respond = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(respond.text)
while BEGINNING_DATE <= TODAY_DATE:
    pixel_creation_endpoint = f"{pixala_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"
    pixel_data = {
        "date": BEGINNING_DATE,
        "quantity": QUANTITY,
    }
    respond = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
    print(respond.text)
    BEGINNING_DATE = (datetime.strptime(BEGINNING_DATE, "%Y%m%d") + timedelta(days=1)).strftime("%Y%m%d")


# respond = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
# print(respond.text)

# update_endpoint = f"{pixala_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{TODAY_DATE}"
# upate_data = {
#     "quantity": "40.5",
# }

# respond = requests.put(url=update_endpoint, json=upate_data, headers=headers)
# print(respond.text)

# delete_endpoint = f"{pixala_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{BEGINNING_DATE}"
# respond = requests.delete(url=delete_endpoint, headers=headers)
# print(respond.text)