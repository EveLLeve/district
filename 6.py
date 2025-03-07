import sys

import requests
from get_params import get_params_ppo

toponym_to_find = " ".join(sys.argv[1:])

search_api_server = "https://search-maps.yandex.ru/v1/"
api_key = "dda3ddba-c9ea-4ead-9010-f43fbc15c6e3"

search_params = get_params_ppo(api_key, text=toponym_to_find, type1="geo")

response = requests.get(search_api_server, params=search_params)
if not response:
    print(response.url)
    sys.exit(1)

json_response = response.json()

organizations = json_response["features"]
point = organizations[0]["geometry"]["coordinates"]

geocoder_api_server = "http://geocode-maps.yandex.ru/1.x/"

geocoder_params = {
    "apikey": "8013b162-6b42-4997-9691-77b7074026e0",
    "geocode": ','.join(map(str, point)),
    "kind": "district",
    "format": "json"}

response = requests.get(geocoder_api_server, params=geocoder_params)

if not response:
    sys.exit(2)

json_response = response.json()
toponym = json_response["response"]["GeoObjectCollection"]["featureMember"][0]["GeoObject"]["metaDataProperty"]
district = toponym["GeocoderMetaData"]["Address"]["Components"][-1]["name"]
print(district)
