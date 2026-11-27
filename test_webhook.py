import requests


user_message = " tpdays , latest news on putin with indian boy , in 4 line ."

request_message = {"message": user_message}

url = "https://rkn8n5.app.n8n.cloud/webhook/ef55f48a-b4a6-4518-a045-832ee00fd812"

response = requests.post(url, json=request_message)

print(response.status_code)

print(response.json()[0]["output"])



# print("Status Code:", response.status_code)
# print("Response Text:", repr(response.text))
# print("Content-Type:", response.headers.get("Content-Type"))
