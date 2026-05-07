#weather application using weather api
#6-MAY-2026
from dotenv import load_dotenv
import os
import requests
import sys

load_dotenv()
API_KEY = os.getenv("API_KEY")
#takes in whatever is after "python weather.py"
#EG "python weather.py Dublin,IE"
city = sys.argv[1]

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

#go to url and bring back whatever the server responded with
response = requests.get(url)
if response.status_code == 200:
    data = response.json()

    #pick data we want from the data recieved from weather api
    city_name = data["name"]
    main_desc = data["weather"][0]["main"]
    description = data["weather"][0]["description"]
    temperature = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]


    #display weather data
    print(f"What is the weather like in {city_name}?")
    print(f"\t{main_desc}")
    print(f"\t  {description}")
    print(f"\tTemperature: {temperature}\u00b0C")
    print(f"\t->Feels like: {feels_like}\u00b0C")
elif response.status_code == 404:
    print("City not found, check your spelling!")
else:
    print(f"Something went wrong :( {response.status_code}")
