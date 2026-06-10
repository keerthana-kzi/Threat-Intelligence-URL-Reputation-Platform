import requests
import base64

API_KEY = "f1232aa9b67204b160bc4380dd32e1a9afcf6235a937bc808c07f7dc3b9fb2f7"

def get_url_report(url):

    url_id = base64.urlsafe_b64encode(url.encode()).decode().strip("=")

    headers = {
        "x-apikey": API_KEY
    }

    response = requests.get(
        f"https://www.virustotal.com/api/v3/urls/{url_id}",
        headers=headers
    )

    return response.json()