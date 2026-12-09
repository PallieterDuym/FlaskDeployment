from flask import Flask
from flask import request
from flask import render_template
import datetime
import requests
from geopy.geocoders import Nominatim

microweb_app = Flask(__name__)

def get_coordinates(city):
    geolocator = Nominatim(user_agent="flask_microweb_app")
    location = geolocator.geocode(city, timeout=10)
    if location is None:
        return None
    return location.latitude, location.longitude

@microweb_app.route("/")
def main():
    return render_template("index.html", datetime_now=datetime.datetime.now())

@microweb_app.route("/map")
def show_map():
    city = request.args.get("city", "Brussel")
    coords = get_coordinates(city)
    if coords is None:
        return "City not found: " + city, 404
    lat, lon = coords
    return render_template("map.html", city=city, lat=lat, lon=lon)

@microweb_app.route("/weather")
def show_weather():
    city = request.args.get("city", "Brussel")
    coords = get_coordinates(city)
    if coords is None:
        return "City not found: " + city, 404
    lat, lon = coords

    r = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": lat, "longitude": lon, "current_weather": "true"},
        timeout=10,
    )
    r.raise_for_status()
    current = r.json()["current_weather"]

    return render_template(
        "weather.html",
        city=city,
        temperature=current["temperature"],
        windspeed=current["windspeed"],
        time=current["time"],
    )

if __name__ == "__main__":
    microweb_app.run(host="0.0.0.0", port=5555)