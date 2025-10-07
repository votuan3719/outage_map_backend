import json
import requests

API_KEY = None

def get_coordinates(address):
    url = "https://api.mapbox.com/geocoding/v5/mapbox.places/{}.json?access_token={}&limit=1".format(address, API_KEY)

    response = requests.get(url)
    if response:
        data = response.json()
        longitude, latitude = data['features'][0]['center']

        return latitude, longitude    
    
def request_coordinates(address, city, state, zip_code):
    full_address = "{}, {}, {}, {}".format(address, city, state, zip_code)
    coordinates = get_coordinates(full_address)
    
    return coordinates