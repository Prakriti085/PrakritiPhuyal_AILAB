import requests
response = requests.get("https://api.github.com")
print("this is status code",response.status_code)
jsonresponse=response.json()
print("this is jason:",jsonresponse)
print("this is json response of current url key :",jsonresponse["current_user_url"])
