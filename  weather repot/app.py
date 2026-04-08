from dotenv import load_dotenv
import os
import requests

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")
cities = [
    "Hyderabad",
    "Warangal",
    "Karimnagar",
    "Nizamabad",
    "Khammam",
    "Nalgonda",
    "Adilabad",
    "Mahabubnagar",
    "Medak",
    "Siddipet"
]

print("TELANGANA WEATHER REPORT")
print("---------------------------")

for city in cities:

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        wind = data["wind"]["speed"]

        print("\nCity:", city)
        print("Temperature:", temp, "°C")
        print("Humidity:", humidity, "%")
        print("Weather:", weather)
        print("Wind Speed:", wind, "m/s")

    else:
        print("Could not fetch weather for", city)