import requests
from datetime import datetime

# ---------------- CONFIG ----------------
PIXELA_ENDPOINT = "https://pixe.la/v1/users"
USERNAME = "yourusername"
TOKEN = "yourtoken123"
GRAPH_ID = "graph1"

# ---------------- STEP 1: Create User ----------------
user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

# Run only once to create a user
# response = requests.post(url=PIXELA_ENDPOINT, json=user_params)
# print(response.text)

# ---------------- STEP 2: Create Graph ----------------
graph_endpoint = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs"

graph_config = {
    "id": GRAPH_ID,
    "name": "Coding Graph",
    "unit": "Hour",
    "type": "int",
    "color": "shibafu",  # green
}

headers = {
    "X-USER-TOKEN": TOKEN
}

# Run only once to create a graph
# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

# ---------------- STEP 3: Add a Pixel (Post Data) ----------------
pixel_creation_endpoint = f"{graph_endpoint}/{GRAPH_ID}"

today = datetime.now().strftime("%Y%m%d")

pixel_data = {
    "date": today,
    "quantity": "2",  # Example: 2 hours of coding
}

response = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
print(response.text)

# ---------------- STEP 4: Update a Pixel (Put Request) ----------------
update_endpoint = f"{pixel_creation_endpoint}/{today}"

new_pixel_data = {
    "quantity": "3"
}

# response = requests.put(url=update_endpoint, json=new_pixel_data, headers=headers)
# print(response.text)

# ---------------- STEP 5: Delete a Pixel ----------------
# response = requests.delete(url=update_endpoint, headers=headers)
# print(response.text)
